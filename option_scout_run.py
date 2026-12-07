"""Option scout job: a broad, daily search for option plays that our own model says have a high
chance of profit AND a positive expected profit after costs that survives a stressed model.
Advisory only: no broker connection, no orders. Spec: docs/option-scout.md.

Runs on a GitHub runner (.github/workflows/option-scout.yml), so it never draws on the Claude
usage allowance the trading routine needs.
  - Universe: every US stock FMP lists above the market-cap floor, plus liquid ETFs (about 500
    names). Not the names Ryan usually asks about: the whole list, every day.
  - Option chains: Alpaca's free options data (the "indicative" feed of a free Alpaca account;
    keys in the ALPACA_KEY_ID / ALPACA_SECRET_KEY repo secrets) for bid, ask and greeks, and
    Alpaca's contract list for open interest. Cboe's free feed refuses GitHub's runners
    (measured 2026-12-07), so it is not used. Prices: FMP daily closes and past earnings dates.
  - Each name: our forecast distribution at every expiry 14 to 70 days out, every single leg and
    vertical priced against it (option_scout.py), keep the survivors, best one per name.
  - Writes option_scout_report.md (the card) and option_scout.json (state), appends the day's top
    plays to option_scout_log.json and scores every logged play whose expiry has passed. That log
    is the forward test: it is how we find out whether the model's edge is real.

  python3 option_scout_run.py              normal run (needs FMP_API_KEY and the Alpaca keys); one
                                           scan per trading day
  python3 option_scout_run.py --force      scan now even if today is done or it is too early
  python3 option_scout_run.py --only AAPL,SPY --dry   test a few names, write nothing
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import option_scout as osc
from sleeves import HOLIDAYS

HERE = Path(__file__).resolve().parent
FMP = "https://financialmodelingprep.com/stable"
ALPACA_SNAPS = "https://data.alpaca.markets/v1beta1/options/snapshots/{}"
ALPACA_CONTRACTS = "https://paper-api.alpaca.markets/v2/options/contracts"
ALPACA_GAP = 0.35                 # seconds between Alpaca calls: about 170 a minute (free plan: 200)
STRIKE_BAND = 0.5                 # strikes within 50% of the last close
RISK_FREE = 0.04                  # only used to read the spot from put-call parity
VERBOSE = False                   # test scans (--only) print each name's status and a sample of quotes
_err_seen: set = set()
ET = ZoneInfo("America/New_York")
MODEL = HERE / "option_scout_model.json"
STATE = HERE / "option_scout.json"
REPORT = HERE / "option_scout_report.md"
LOG = HERE / "option_scout_log.json"
CONFIG = HERE / "option_scout_config.json"

ETFS = ["SPY", "QQQ", "IWM", "DIA", "XLE", "XLF", "XLK", "XLV", "XLU", "XLI", "XLP", "XLY", "SMH",
        "XBI", "GLD", "SLV", "TLT", "EEM", "KRE", "XOP", "GDX", "ARKK", "HYG", "FXI", "EWZ", "USO"]
SCAN_AFTER_ET = (10, 30)          # first scan of the day at or after 10:30 ET (spreads settled)


def defaults() -> dict:
    return {"max_risk": 500.0, "min_pop": osc.MIN_POP, "max_pop": osc.MAX_POP, "min_market_cap": 10e9, "max_names": 550,
            "top": 10, "log_top": 10}


def load(path: Path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


# ------------------------------------------------------------------ data

def http_json(url: str, headers=None, tries: int = 4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=headers or {})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            host = urllib.parse.urlsplit(url)
            if "alpaca" in host.netloc and (e.code, host.path) not in _err_seen:
                _err_seen.add((e.code, host.path))      # path only: the query can carry nothing secret, but stay terse
                try:
                    body = e.read().decode(errors="replace")[:200]
                except Exception:  # noqa: BLE001
                    body = ""
                print(f"alpaca HTTP {e.code} {host.netloc}{host.path}: {body}")
            if e.code in (403, 404):
                return None
            if e.code in (429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(2 * (i + 1))
                continue
            return None
        except Exception:  # noqa: BLE001
            if i < tries - 1:
                time.sleep(2 * (i + 1))
                continue
            return None
    return None


def fmp(path: str, key: str):
    sep = "&" if "?" in path else "?"
    return http_json(f"{FMP}/{path}{sep}apikey={key}")


def universe(key: str, cfg: dict) -> list[str]:
    rows = fmp(f"company-screener?marketCapMoreThan={int(cfg['min_market_cap'])}&isActivelyTrading=true"
               f"&isEtf=false&isFund=false&country=US&limit=3000", key) or []
    rows = [r for r in rows if isinstance(r, dict) and r.get("symbol")
            and (r.get("exchangeShortName") or r.get("exchange") or "").upper() in ("NASDAQ", "NYSE", "AMEX", "NYSE ARCA", "")
            and re.fullmatch(r"[A-Z]{1,5}", r["symbol"])]
    rows.sort(key=lambda r: -(r.get("marketCap") or 0))
    syms = [r["symbol"] for r in rows[: cfg["max_names"]]]
    return ETFS + [s for s in syms if s not in ETFS]


def closes(sym: str, key: str, today: date) -> tuple[list[str], list[float]]:
    js = fmp(f"historical-price-eod/light?symbol={urllib.parse.quote(sym)}"
             f"&from={today - timedelta(days=3 * 366)}&to={today}", key) or []
    rows = sorted((r["date"], float(r["price"])) for r in js if isinstance(r, dict) and r.get("price"))
    return [d for d, _ in rows], [p for _, p in rows]


def past_earnings(sym: str, key: str, today: date) -> list[str]:
    js = fmp(f"earnings?symbol={urllib.parse.quote(sym)}&limit=20", key) or []
    return sorted({r["date"][:10] for r in js if isinstance(r, dict) and r.get("date")
                   and r["date"][:10] <= today.isoformat()
                   and (r.get("epsActual") is not None or r.get("revenueActual") is not None)})


def next_earnings(key: str, today: date) -> dict[str, str]:
    js = fmp(f"earnings-calendar?from={today}&to={today + timedelta(days=80)}", key) or []
    out: dict[str, str] = {}
    for r in js:
        if isinstance(r, dict) and r.get("symbol") and r.get("date"):
            d = r["date"][:10]
            if r["symbol"] not in out or d < out[r["symbol"]]:
                out[r["symbol"]] = d
    return out


OCC = re.compile(r"^(?P<root>[A-Z.]+?)(?P<yy>\d{2})(?P<mm>\d{2})(?P<dd>\d{2})(?P<cp>[CP])(?P<k>\d{8})$")


def parse_alpaca(snaps: dict, contracts: list[dict]) -> dict[str, dict]:
    """Alpaca option snapshots + contract list -> {expiry: {"calls": {K: quote}, "puts": {K: quote}}}.
    Open interest comes from the contract list; a contract missing from it gets 0 and fails the
    liquidity test."""
    oi, oi_date = {}, {}
    for c in contracts or []:
        if isinstance(c, dict) and c.get("symbol"):
            oi_date[c["symbol"]] = c.get("open_interest_date")
            try:
                oi[c["symbol"]] = int(float(c.get("open_interest") or 0))
            except (TypeError, ValueError):
                oi[c["symbol"]] = 0
    out: dict[str, dict] = {}
    for occ, sn in (snaps or {}).items():
        m = OCC.match(str(occ))
        if not m or not isinstance(sn, dict):
            continue
        qt = sn.get("latestQuote") or {}
        g = sn.get("greeks") or {}
        exp = f"20{m['yy']}-{m['mm']}-{m['dd']}"
        k = int(m["k"]) / 1000.0
        q = {"bid": float(qt.get("bp") or 0), "ask": float(qt.get("ap") or 0), "oi": oi.get(occ, 0),
             "delta": g.get("delta"), "iv": sn.get("impliedVolatility"), "t": qt.get("t"),
             "oi_date": oi_date.get(occ)}
        side = "calls" if m["cp"] == "C" else "puts"
        out.setdefault(exp, {"calls": {}, "puts": {}})[side][k] = q
    return out


def _mid(q: dict) -> float:
    return (q["bid"] + q["ask"]) / 2


def parity_spot(chain: dict, today: date, ref: float, r: float = RISK_FREE) -> float | None:
    """The stock price the option quotes themselves imply: put-call parity (C - P + K e^-rT) on the
    three strikes nearest the last close, on the nearest expiry at least 7 days out, median taken.
    It carries the quotes' own timestamp, so a delayed chain is never priced against a newer stock
    price. Dividends before that expiry are ignored (a few tenths of a percent at most)."""
    for exp in sorted(chain):
        dte = (date.fromisoformat(exp) - today).days
        if dte < 7:
            continue
        c, p = chain[exp]["calls"], chain[exp]["puts"]
        ks = [k for k in c if k in p and c[k]["bid"] > 0 and c[k]["ask"] >= c[k]["bid"]
              and p[k]["bid"] > 0 and p[k]["ask"] >= p[k]["bid"]]
        ks = sorted(ks, key=lambda k: abs(k - ref))[:3]
        if len(ks) < 2:
            continue
        t = dte / 365.0
        vals = sorted(_mid(c[k]) - _mid(p[k]) + k * math.exp(-r * t) for k in ks)
        return vals[len(vals) // 2]
    return None


_alp_lock = threading.Lock()
_alp_last = [0.0]


def alpaca_headers() -> dict | None:
    k, sec = os.environ.get("ALPACA_KEY_ID", ""), os.environ.get("ALPACA_SECRET_KEY", "")
    if not (k and sec):
        return None
    return {"APCA-API-KEY-ID": k, "APCA-API-SECRET-KEY": sec, "Accept": "application/json"}


def alpaca_pages(url: str, params: dict, field: str, headers: dict, max_pages: int = 25):
    """Every page of an Alpaca list, spaced to stay under the free plan's rate limit. None when the
    first page fails (refused or unreachable)."""
    parts, token = [], None
    for _ in range(max_pages):
        with _alp_lock:
            wait = _alp_last[0] + ALPACA_GAP - time.time()
            if wait > 0:
                time.sleep(wait)
            _alp_last[0] = time.time()
        q = {**params, **({"page_token": token} if token else {})}
        js = http_json(url + "?" + urllib.parse.urlencode(q), headers)
        if js is None:
            return parts or None
        parts.append(js.get(field) or ({} if field == "snapshots" else []))
        token = js.get("next_page_token")
        if not token:
            break
    return parts


def alpaca_chain(sym: str, today: date, ref: float, headers: dict):
    """(status, chain) for the expiries in the scout's window and strikes within STRIKE_BAND of the
    last close."""
    lo, hi = today + timedelta(days=osc.MIN_DTE), today + timedelta(days=osc.MAX_DTE)
    band = {"strike_price_gte": f"{ref * (1 - STRIKE_BAND):.2f}", "strike_price_lte": f"{ref * (1 + STRIKE_BAND):.2f}"}
    snaps = alpaca_pages(ALPACA_SNAPS.format(urllib.parse.quote(sym)),
                         {"feed": "indicative", "limit": 1000, "expiration_date_gte": lo.isoformat(),
                          "expiration_date_lte": hi.isoformat(), **band}, "snapshots", headers)
    if snaps is None:
        return "chain refused or unreachable", {}
    merged = {k: v for part in snaps for k, v in part.items()}
    if not merged:
        return "no chain", {}
    cons = alpaca_pages(ALPACA_CONTRACTS, {"underlying_symbols": sym, "status": "active", "limit": 10000,
                                           "expiration_date_gte": lo.isoformat(),
                                           "expiration_date_lte": hi.isoformat(), **band},
                        "option_contracts", headers)
    if cons is None:
        return "no open interest", {}
    return "ok", parse_alpaca(merged, [c for part in cons for c in part])


# ------------------------------------------------------------------ per name

def trading_days(today: date, exp: date) -> int:
    hol = {date.fromisoformat(h) for h in HOLIDAYS}
    return osc.trading_days_between(today, exp, hol)


def own_ratios(ds: list[str], px: list[float], earn_dates: list[str]) -> tuple[set[int], list[float]]:
    """Indexes of earnings-reaction returns, and each reaction in units of the base daily sigma
    known the day before."""
    rets = osc.log_returns(px)
    skip: set[int] = set()
    for d in earn_dates:
        p = next((i for i, x in enumerate(ds) if x >= d), None)
        if p is None:
            continue
        cand = [j for j in (p - 1, p) if 0 <= j < len(rets)]
        if cand:
            skip.add(max(cand, key=lambda j: abs(rets[j])))
    ratios = []
    for j in sorted(skip):
        vi = osc.variance_inputs(rets[:j], {s for s in skip if s < j})
        if vi:
            s = math.sqrt(0.5 * vi["ewma"] + 0.5 * vi["y1"])
            if s > 0:
                ratios.append(rets[j] / s)
    return skip, ratios


def scan_name(sym: str, key: str, today: date, model: dict, cfg: dict, nxt: dict[str, str],
              headers: dict) -> dict:
    ds, px = closes(sym, key, today)
    if len(px) < 300:
        return {"sym": sym, "status": "short history"}
    status, chain = alpaca_chain(sym, today, px[-1], headers)
    if status != "ok":
        return {"sym": sym, "status": status}
    spot = parity_spot(chain, today, px[-1])
    if not spot:
        return {"sym": sym, "status": "no two-sided quotes near the money"}
    if abs(spot / px[-1] - 1) > 0.25:
        return {"sym": sym, "status": "spot mismatch"}
    if VERBOSE:
        sample_quotes(sym, chain, today, spot, px[-1])
    exps = []
    for e in chain:
        ed = date.fromisoformat(e)
        dte = (ed - today).days
        if osc.MIN_DTE <= dte <= osc.MAX_DTE:
            exps.append((e, ed, dte))
    if not exps:
        return {"sym": sym, "status": "no expiry in window"}
    earn = [] if sym in ETFS else past_earnings(sym, key, today)
    skip, ratios = own_ratios(ds, px, earn)
    vi = osc.variance_inputs(osc.log_returns(px), skip)
    if not vi:
        return {"sym": sym, "status": "no vol"}
    nd = nxt.get(sym)
    state = osc.setup_state(px)
    plays = []
    for e, ed, dte in exps:
        h = trading_days(today, ed)
        sig = osc.daily_sigma(vi, h, model)
        spans = bool(nd and today.isoformat() <= nd <= e)
        jumps = osc.earnings_jumps(ratios, model) if spans else None
        plays += osc.score_expiry(sym, e, dte, h, float(spot), sig, chain[e]["calls"], chain[e]["puts"],
                                  model, jumps, cfg["max_risk"], cfg["min_pop"], state, cfg["max_pop"])
    for p in plays:
        p["next_earnings"] = nd
    return {"sym": sym, "status": "ok", "n": len(plays), "plays": plays, "spot": round(spot, 2), "setup": state,
            "sigma_ann": round(osc.daily_sigma(vi, 21, model) * math.sqrt(osc.TRADING_DAYS), 4)}


def sample_quotes(sym: str, chain: dict, today: date, spot: float, last: float) -> None:
    """Test scans only: the expiry nearest 30 days and the two strikes either side of the spot, so the
    quotes can be checked by hand against another broker's."""
    e = min(chain, key=lambda x: abs((date.fromisoformat(x) - today).days - 30))
    print(f"{sym} spot {spot:.2f} (parity) vs last close {last:.2f}; expiry {e}")
    for side in ("calls", "puts"):
        ks = sorted(chain[e][side], key=lambda k: abs(k - spot))[:4]
        for k in sorted(ks):
            q = chain[e][side][k]
            print(f"  {side[:-1]:4s} {k:>8.2f}  bid {q['bid']:.2f} ask {q['ask']:.2f}  oi {q['oi']} ({q.get('oi_date')})  iv {q['iv']}  t {q['t']}")


# ------------------------------------------------------------------ forward test

def score_log(log: list[dict], key: str, today: date) -> list[dict]:
    """Settle every logged play whose expiry has passed, at the underlying's close on expiry."""
    cache: dict[str, dict[str, float]] = {}
    for p in log:
        if p.get("settled") or p["expiry"] >= today.isoformat():
            continue
        sym = p["sym"]
        if sym not in cache:
            js = fmp(f"historical-price-eod/light?symbol={urllib.parse.quote(sym)}"
                     f"&from={p['expiry']}&to={today}", key) or []
            cache[sym] = {r["date"]: float(r["price"]) for r in js if isinstance(r, dict) and r.get("price")}
        s = cache[sym].get(p["expiry"])
        if s is None:
            later = sorted(d for d in cache[sym] if d >= p["expiry"])
            if not later or (date.fromisoformat(later[0]) - date.fromisoformat(p["expiry"])).days > 4:
                continue
            s = cache[sym][later[0]]
        legs = [{"type": lg["type"], "strike": lg["strike"], "qty": lg["qty"]} for lg in p["legs"]]
        quotes = [{"bid": lg["bid"], "ask": lg["ask"]} for lg in p["legs"]]
        e = osc.evaluate(legs, quotes, [s])
        p.update({"settled": True, "settle_price": s, "pnl": round(e["ev"], 2), "won": e["ev"] > 0})
    return log


def record(log: list[dict]) -> dict:
    """The forward test's running record: all settled plays, and split by strategy."""
    def one(done):
        if not done:
            return {"n": 0}
        n = len(done)
        brier = sum((p["pop"] - (1.0 if p["won"] else 0.0)) ** 2 for p in done) / n
        return {"n": n, "won": sum(p["won"] for p in done), "pnl": round(sum(p["pnl"] for p in done), 2),
                "risk": round(sum(p["risk"] for p in done), 2),
                "pop_said": round(sum(p["pop"] for p in done) / n, 4),
                "ev_said": round(sum(p["ev"] for p in done), 2), "brier": round(brier, 4)}
    done = [p for p in log if p.get("settled")]
    out = one(done)
    out["by_strategy"] = {k: one([p for p in done if p.get("strategy", "price") == k]) for k in ("dip", "price")}
    out["open"] = sum(1 for p in log if not p.get("settled"))
    return out


# ------------------------------------------------------------------ card

KIND = {"long_call": "Buy call", "long_put": "Buy put", "short_put": "Sell put (cash-secured)",
        "call_debit": "Call debit spread", "put_debit": "Put debit spread",
        "put_credit": "Put credit spread", "call_credit": "Call credit spread"}


def describe(p: dict) -> str:
    legs = " / ".join(f"{'BUY' if lg['qty'] > 0 else 'SELL'} {lg['strike']:g}{'C' if lg['type'] == 'call' else 'P'}"
                      for lg in p["legs"])
    exp = date.fromisoformat(p["expiry"])
    return f"{p['sym']} {exp.strftime('%b')} {exp.day} {legs}"


def money(x: float) -> str:
    return f"-${abs(x):,.0f}" if x < 0 else f"${x:,.0f}"


def card(top: list[dict], st: dict, rec: dict, asof: str, cfg: dict) -> str:
    L = [f"# Option scout {asof[:10]}: {len(top)} play{'s' if len(top) != 1 else ''} from {st['scanned']} names"
         if top else f"# Option scout {asof[:10]}: no play cleared the bar ({st['scanned']} names scanned)", ""]
    L.append(f"Scanned {st['scanned']} names ({st['with_chain']} with a liquid chain), "
             f"{st['passed']} plays passed every test. Quotes are Alpaca's free indicative feed (derived from "
             f"the exchanges' quotes, not the exchanges' own), read at {asof[11:16]}Z. Max loss per play "
             f"capped at {money(cfg['max_risk'])}.")
    if st["with_chain"] == 0:
        L.append("")
        L.append("**No option quotes came back from Alpaca**, so nothing was scanned: "
                 + ", ".join(f"{k} {v}" for k, v in sorted(st.get("status_counts", {}).items())) + ".")
    L.append("")
    if top:
        L += ["| # | Why | Play | Price | Our chance of profit | Market's | Expected profit (worst case) | Max loss | Breakeven |",
              "|---|---|---|---|---|---|---|---|---|"]
        for i, p in enumerate(top, 1):
            px = p["entry"]
            price = f"{'pay' if px > 0 else 'collect'} ${abs(px):.2f}"
            mk = f"{p['pop_mkt']:.0%}" if p.get("pop_mkt") is not None else "-"
            ern = f" (earnings {p['next_earnings']})" if p.get("earnings_in_window") else ""
            why = "dip in uptrend" if p.get("strategy") == "dip" else "our odds"
            L.append(f"| {i} | {why} | {KIND[p['kind']]}: {describe(p)}{ern} | {price} | {p['pop']:.0%} | {mk} | "
                     f"{money(p['ev'])} ({money(p['ev_worst'])}) | {money(p['risk'])} | {p['breakeven']:.2f} |")
        L += ["", "How to read it: price is per share (x100 per contract), a limit at the middle of the "
              "bid and ask, moved toward the touch only if it does not fill. Expected profit is per "
              "contract after costs, held to expiry; the number in brackets is the worst of our "
              "stressed models (volatility 20% lower, 25% higher, no upward drift). 'Market's' is the chance the "
              "option prices themselves imply. Nothing rated above 95% is listed: past that our odds are decided "
              "in the far tail, where they ran several times too low. Re-quote before placing; skip a play whose "
              "price moved."]
    L += ["", "## Is it working? (forward test, every play the scout has listed)", ""]
    if rec.get("n"):
        L.append(f"{rec['n']} plays settled ({rec.get('open', 0)} still open): {rec['won']} profitable "
                 f"({rec['won'] / rec['n']:.0%}; the model said {rec['pop_said']:.0%}). Total {money(rec['pnl'])} on "
                 f"{money(rec['risk'])} at risk; the model expected {money(rec['ev_said'])}. Brier {rec['brier']:.3f} "
                 f"(lower is better; 0.25 = a coin flip).")
        for k, label in (("dip", "Dip in uptrend"), ("price", "All other plays")):
            r = rec["by_strategy"].get(k) or {}
            if r.get("n"):
                L.append(f"- {label}: {r['n']} settled, {r['won']} profitable ({r['won'] / r['n']:.0%} vs "
                         f"{r['pop_said']:.0%} said), {money(r['pnl'])} on {money(r['risk'])} at risk.")
    else:
        L.append(f"No listed play has expired yet ({rec.get('open', 0)} open). The first results arrive two to ten "
                 "weeks after the first card. Treat every play as untested until about 30 have settled.")
    L += ["", "**What the evidence says (option_scout_results.md):** tested on 229 stocks and ETFs, 2019-2026, "
          "after fitting on 2010-2018. Our chances beat the textbook bell curve at every horizon and handle "
          "earnings far better (where the bell curve said 9%, 17% happened; we said 10% and 10% happened). In "
          "the middle range ours run about 3 points high (we said 60%, 56% happened), so read the 60% bar as "
          "about 57%. A dip in an uptrend added nothing to the odds. On real SPY put prices 2017-2026 our "
          "chance of a loss was closer to the truth than the market's (we said 14%, 13.8% happened, the VIX "
          "implied 20%); where we said 99% or better, a loss came 3.2% of the time, not 0.7%, which is why the "
          "list stops at 95%. Our RANKING was backwards: the fifth of puts we rated best lost $1.11 per $1,000 "
          "of margin and the fifth we rated worst made $5.33. So the list is not an edge yet; the forward "
          "test above is how we find out. Most plays are premium sales: they win often and lose several "
          "times the credit when they lose. One or two at a time, with money you can lose. Advisory only; "
          "nothing is placed for you."]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ main

def due(now: datetime, state: dict, force: bool) -> bool:
    if force:
        return True
    et = now.astimezone(ET)
    d = et.date()
    if d.weekday() >= 5 or d.isoformat() in HOLIDAYS:
        return False
    if (et.hour, et.minute) < SCAN_AFTER_ET or et.hour >= 16:
        return False
    return state.get("last_scan_date") != d.isoformat()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    key = os.environ.get("FMP_API_KEY", "")
    if not key:
        print("FMP_API_KEY missing")
        return 1
    model = load(MODEL, None)
    if not model:
        print("option_scout_model.json missing: run option_scout_backtest.py first")
        return 1
    cfg = {**defaults(), **load(CONFIG, {})}
    state = load(STATE, {})
    now = datetime.now(timezone.utc)
    if not due(now, state, a.force or bool(a.only)):
        print("not due")
        return 0
    global VERBOSE
    VERBOSE = bool(a.only)
    headers = alpaca_headers()
    if not headers:
        print("::error::ALPACA_KEY_ID / ALPACA_SECRET_KEY missing: no option quotes, nothing scanned")
        return 1
    today = now.astimezone(ET).date()
    syms = [s.strip().upper() for s in a.only.split(",") if s.strip()] or universe(key, cfg)
    nxt = next_earnings(key, today)
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(lambda s: scan_name(s, key, today, model, cfg, nxt, headers), syms))
    plays = [p for r in res if r.get("status") == "ok" for p in r["plays"]]
    top = osc.best_per_symbol(plays, top=cfg["top"])
    no_chain = ("no chain", "chain refused or unreachable", "no open interest", "short history")
    st = {"scanned": len(syms), "with_chain": sum(1 for r in res if r.get("status") not in no_chain),
          "passed": len(plays), "seconds": round(time.time() - t0),
          "status_counts": {k: sum(1 for r in res if r.get("status") == k) for k in {r.get("status") for r in res}}}
    asof = now.strftime("%Y-%m-%dT%H:%MZ")
    log = load(LOG, [])
    log = score_log(log, key, today)
    if not a.dry:
        for p in top[: cfg["log_top"]]:
            log.append({**{k: p[k] for k in ("sym", "expiry", "dte", "kind", "legs", "spot", "entry", "risk",
                                             "ev", "ev_worst", "pop", "pop_mkt", "breakeven", "edge_30d",
                                             "earnings_in_window", "strategy")}, "listed": today.isoformat()})
    rec = record(log)
    text = card(top, st, rec, asof, cfg)
    if VERBOSE:
        for r in res:
            print(f"{r['sym']}: {r.get('status')}" + (f", {r['n']} plays pass" if r.get("status") == "ok" else ""))
    print(text)
    print(json.dumps(st))
    if a.dry:
        return 0
    STATE.write_text(json.dumps({"last_scan_date": today.isoformat(), "asof_utc": asof, "stats": st,
                                 "record": rec, "config": cfg, "top": top}, indent=1))
    LOG.write_text(json.dumps(log, indent=1))
    REPORT.write_text(text)
    gh = os.environ.get("GITHUB_OUTPUT")
    if gh:
        with open(gh, "a") as f:
            f.write(f"notify=yes\ntitle={text.splitlines()[0].lstrip('# ').strip()}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
