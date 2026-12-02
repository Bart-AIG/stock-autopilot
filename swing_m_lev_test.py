"""
SWING_M in 2x funds: is buying the leveraged version of each pick better than the stock?
And does it help to lever up only in an uptrend or right after a bottom?

Ryan, live turns 2026-12-01: "when we find momentum names or other names that meet sleeve
requirements to swing what if instead of buying that name we buy a leveraged version of that
name", then "We just bottomed and seem to be in a uptrend should we consider that in our tests",
then "run the test tonight".

The sleeve is SWING_M exactly as live: each month the top 10 of the 158-name no-hindsight pool
(S&P 100 + Nasdaq-100 as of 2018) by 12-month return, each trading the house swing union
(RSI2 / IBS above its own 200-day, plus the turn of the month), 10% of the sleeve each.
Engine: levx_book.run_book (it reproduces the house SWING_M; see levx_results.md).

Vehicles
  1x            the stock, 1 bp a side
  2x synthetic  daily-reset 2x built from the stock (fee 1.3% + 1 x (T-bill + 1.5%) a year,
                levx_lab.synthetic), at 5 / 15 / 30 bp a side. Measured full spreads on
                2026-11-13: NVDL 6 bp, TSLL 10, AMDL 22, LITX 41-51, AAOX 61, COHX 70-110.
  real or 1x    the most liquid real 2x fund on that stock when one trades >= $2M a day
                (priced off its own bars, cost from levx_book.cost_side), else the stock.
                Real single-stock funds start in 2022, so this one runs 2022-08 on.
Regimes, known at the close they are used (no hindsight)
  UP200         QQQ closes above its 200-day average
  REBOUND       the 60 sessions after the bottom watch first reads >= 70% inside a QQQ
                selloff, false signals included (held-out readings from bottom_backtest.oos,
                the live model for the selloff still open)
Run: FMP_API_KEY=... python3 swing_m_lev_test.py  ->  swing_m_lev_results.md
Data is cached under data/levx_cache/ (gitignored). Yahoo is skipped (it returns 429 here).
"""

from __future__ import annotations

import json
import math
import os
from datetime import date
from types import SimpleNamespace

import numpy as np
import pandas as pd

import levx_data as D

D.yahoo_raw = lambda sym, refresh=False: {"_missing": True}   # FMP only

import bottom_backtest as bb  # noqa: E402
import bottom_watch as bw  # noqa: E402
import levx_book as B  # noqa: E402
import levx_lab as L  # noqa: E402
import levx_universe as U  # noqa: E402
from levx_stage2b import top_n_monthly  # noqa: E402

KEY = os.environ.get("FMP_API_KEY", "")
START, SPLIT = "2019-01-02", "2023-01-01"
REAL_START = "2022-08-01"
COSTS = (0.0005, 0.0015, 0.0030)
MAIN_COST = 0.0015
WINDOW, THRESH = 60, 0.70
OUT = "swing_m_lev_results.md"


# ----------------------------------------------------------------------------- data

def fetch(syms, tries=3):
    """Pull FMP daily bars; re-pull any symbol whose cached result is empty or an error."""
    syms = list(dict.fromkeys(syms))
    D.fetch_many(syms, fn=D.fmp_daily_raw, workers=3)
    for _ in range(tries):
        bad = [s for s in syms if not D.fmp_daily_raw(s)["full"]]
        if not bad:
            return []
        for s in bad:
            D.fmp_daily_raw(s, refresh=True)
    return [s for s in syms if not D.fmp_daily_raw(s)["full"]]


def fund_map(pool):
    """Every real leveraged fund on a pool stock, confirmed by its own prices."""
    p = D.CACHE / "swingm_funds.json"
    if p.exists():
        return json.loads(p.read_text())
    etfs = D._get(f"{D.FMP}/etf-list?apikey={KEY}")
    cands = [e for e in etfs if isinstance(e, dict) and (U.lev_of(e.get("name") or "") or 0) >= 1.5]
    prof = {}

    def get_prof(s):
        js = D._get(f"{D.FMP}/profile?symbol={s}&apikey={KEY}")
        prof[s] = js[0] if isinstance(js, list) and js else {}
    import concurrent.futures as cf
    with cf.ThreadPoolExecutor(3) as ex:
        list(ex.map(get_prof, [e["symbol"] for e in cands]))
    pool_set = set(pool)
    rows = []
    for e in cands:
        s, name = e["symbol"], e.get("name") or ""
        v = prof.get(s) or {}
        if v and v.get("currency") not in (None, "USD"):
            continue
        und, kind = U.und_of(s, name, v.get("description") or "")
        und = {"GOOG": "GOOGL", "BRK.B": "BRK-B"}.get(und, und)
        if kind != "stock" or und not in pool_set or und == s:
            continue
        rows.append({"fund": s, "name": name, "lev": U.lev_of(name), "und": und})
    fetch([r["fund"] for r in rows])
    out = []
    for r in rows:
        f, u = D.daily(r["fund"]), D.daily(r["und"])
        if f is None or u is None:
            r.update(ok=False, why="no data")
            out.append(r)
            continue
        j = pd.concat([f["c"].rename("f"), u["c"].rename("u")], axis=1, sort=True).dropna()
        x = j.pct_change().dropna()
        if len(x) < 15:
            r.update(ok=False, why="overlap < 15 days")
            out.append(r)
            continue
        beta = float(np.cov(x.f, x.u)[0, 1] / np.var(x.u, ddof=1))
        corr = float(x.f.corr(x.u))
        r.update(first=str(j.index[0].date()), beta=round(beta, 3), corr=round(corr, 4),
                 dv60=float(f["dv"].iloc[-60:].median()))
        r["ok"] = bool(abs(beta / r["lev"] - 1) <= 0.20 and corr >= 0.90)
        r["why"] = "" if r["ok"] else f"beta {beta:.2f} vs {r['lev']}, corr {corr:.3f}"
        out.append(r)
    p.write_text(json.dumps(out, indent=1))
    return out


# ----------------------------------------------------------------------------- panels

def like(P1, **arr):
    """A panel with P1's calendar, members and cash but other vehicle arrays."""
    return SimpleNamespace(cal=P1.cal, n=P1.n, members=P1.members, cash=P1.cash, **arr)


def syn2x_panel(P1, cost):
    rc = np.zeros((len(P1.cal), P1.n))
    for j, m in enumerate(P1.members):
        u = D.daily(m["und"])
        s = L.synthetic(u, 2.0, "stock")
        rc[:, j] = np.nan_to_num(s["c"].pct_change().reindex(P1.cal).to_numpy())
    return like(P1, rc=rc, elig=P1.elig.copy(), cost=np.full(rc.shape, cost), real=np.zeros(rc.shape, bool))


def real_or_1x_panel(P1, funds):
    """Per day, the most liquid confirmed 2x fund on the stock (>= $2M a day), else the stock."""
    by_und: dict[str, list[str]] = {}
    for r in funds:
        if r.get("ok") and 1.8 <= r["lev"] <= 2.2:
            by_und.setdefault(r["und"], []).append(r["fund"])
    rc, cost, real = P1.rc.copy(), P1.cost.copy(), np.zeros(P1.rc.shape, bool)
    for j, m in enumerate(P1.members):
        fs = by_und.get(m["und"], [])
        if not fs:
            continue
        rcs, dvs, cs = [], [], []
        for f in fs:
            d = D.daily(f)
            if d is None:
                continue
            d = d.reindex(P1.cal)
            r_ = d["c"].pct_change()
            dv20 = d["dv"].rolling(20, min_periods=10).median().shift(1)
            vol20 = r_.rolling(20, min_periods=10).std().shift(1)
            ok = r_.notna() & d["c"].shift(1).notna() & (dv20 >= 2e6)
            rcs.append(np.where(ok, r_.fillna(0.0), np.nan))
            dvs.append(np.where(ok, dv20.fillna(0.0), -1.0))
            cs.append(B.cost_side(np.nan_to_num(d["px"].to_numpy(), nan=10.0), np.nan_to_num(dv20.to_numpy()),
                                  vol20.to_numpy()))
        if not rcs:
            continue
        dvs, rcs, cs = np.vstack(dvs), np.vstack(rcs), np.vstack(cs)
        pick = dvs.argmax(0)
        has = dvs.max(0) >= 0
        t = np.arange(len(P1.cal))
        rc[has, j] = rcs[pick[has], t[has]]
        cost[has, j] = cs[pick[has], t[has]]
        real[has, j] = True
    return like(P1, rc=rc, elig=P1.elig.copy(), cost=cost, real=real)


def stack(Pa, Pb):
    """Two copies of every name: columns 0..n-1 from Pa, n..2n-1 from Pb."""
    return SimpleNamespace(cal=Pa.cal, n=2 * Pa.n, cash=Pa.cash,
                           rc=np.hstack([Pa.rc, Pb.rc]), elig=np.hstack([Pa.elig, Pb.elig]),
                           cost=np.hstack([Pa.cost, Pb.cost]), real=np.hstack([Pa.real, Pb.real]))


def run(P, want, start="2018-06-01"):
    st = B.run_book(P, want, K=10, fresh_only=False, start=start)
    return pd.Series(st["r"], index=st["idx"]), st


def switched(P1, P2, want, reg):
    """2x while the regime is on at the close, 1x otherwise (a flip while held is a swap)."""
    r = reg[:, None]
    w = np.hstack([want & ~r, want & r])
    return run(stack(P1, P2), w)


def real_share(P, want, s):
    """Share of held position-days that were in a real fund."""
    i0 = int(np.searchsorted(P.cal, s.index[0]))
    held = want[i0 - 1:len(P.cal) - 1]
    rl = P.real[i0:len(P.cal)]
    return float((held & rl).sum() / max(held.sum(), 1))


# ----------------------------------------------------------------------------- regimes

def up200(cal):
    q = D.daily("QQQ")["c"]
    return (q > q.rolling(200).mean()).reindex(cal).fillna(False).to_numpy(bool)


def bars_from_fmp(sym, after):
    f = D.fmp_daily_raw(sym)["full"]
    rows = sorted((r for r in f if r["date"] > after), key=lambda r: r["date"])
    return rows


def rebound(cal):
    """REBOUND flag per day and the list of signals (date, reading, true bottom or not)."""
    vix, hyg, ief, rsp, spyc = (bb.closes(x) for x in ("VIX", "HYG", "IEF", "RSP", "SPY"))
    bars, scans = {}, {}
    for s in ("QQQ", "SPY"):
        Bs = bb.load(s)
        for r in bars_from_fmp(s, Bs["d"][-1]):
            for k, f in (("d", "date"), ("o", "open"), ("h", "high"), ("l", "low"), ("c", "close"), ("v", "volume")):
                Bs[k].append(r[f])
        bars[s] = Bs
        scans[s] = bw.scan(s, Bs, vix, hyg, ief, rsp, spyc)
    ALL = [r for s in scans for r in scans[s][0] if r["y"] is not None]
    rows, pred, y, w, _ = bb.oos(bb.FEATS, ALL)
    knots = bb.isotonic(pred, y, w)
    held_out = {id(r): bb.calibrate(p, knots) for r, p in zip(rows, pred)}
    _, X, yy, ww = bb.design(bb.FEATS, ALL)
    mu, sd = X.mean(0), X.std(0)
    b = bb.fit((X - mu) / sd, yy, ww)
    Bq = bars["QQQ"]
    first: dict = {}
    for r in scans["QQQ"][0]:
        if id(r) in held_out:
            p = held_out[id(r)]
        elif all(r.get(f) is not None for f in bb.FEATS):
            x = np.array([bb.val(f, r) for f in bb.FEATS])
            p = bb.calibrate(1 / (1 + math.exp(-(b[0] + ((x - mu) / sd) @ b[1:]))), knots)
        else:
            continue
        if p >= THRESH and r["ep"] not in first:
            first[r["ep"]] = (Bq["d"][r["i"]] if "i" in r else r["date"], p, r["y"])
    flag = np.zeros(len(cal), bool)
    sigs = []
    for ep, (d, p, yv) in sorted(first.items(), key=lambda t: t[1][0]):
        t0 = int(np.searchsorted(cal, pd.Timestamp(d)))
        if t0 >= len(cal) or cal[t0] != pd.Timestamp(d):
            t0 = min(t0, len(cal) - 1)
        flag[t0:t0 + WINDOW] = True     # positions set at these closes, so returns t0+1 .. t0+60
        sigs.append({"date": str(pd.Timestamp(d).date()), "p": p, "true": yv, "t0": t0})
    return flag, sigs


# ----------------------------------------------------------------------------- report helpers

def st_cells(s, periods):
    out = []
    for a, b_ in periods:
        x = s[(s.index >= a) & (s.index <= b_)].to_numpy()
        st = L.stats(x)
        out.append(f"{L.fmt_pct(st['cagr'])} / {L.fmt_pct(st['mdd'], 0)}")
    return out


def combine(weights, sleeves: pd.DataFrame) -> pd.Series:
    """Monthly rebalance to the weights (levx_mix.combine / mix_optimizer.combine)."""
    bal, month, out = np.array(weights, float), None, []
    w = np.array(weights, float)
    for d, row in zip(sleeves.index, sleeves.to_numpy()):
        m = (d.year, d.month)
        if m != month:
            bal, month = w * bal.sum() if month else w.copy(), m
        tot = bal.sum()
        bal = bal * (1 + row)
        out.append(bal.sum() / tot - 1)
    return pd.Series(out, index=sleeves.index)


def regime_stats(s, mask_by_day):
    """Annualised return and worst drawdown of the days a regime held (compounded on those days)."""
    x = s[mask_by_day.reindex(s.index).fillna(False).to_numpy(bool)].to_numpy()
    if len(x) < 5:
        return "n/a", "n/a", 0
    eq = np.cumprod(1 + x)
    ann = eq[-1] ** (252 / len(x)) - 1
    dd = (eq / np.maximum.accumulate(eq) - 1).min()
    return L.fmt_pct(ann), L.fmt_pct(dd, 0), len(x)


# ----------------------------------------------------------------------------- main

def main():
    pool = L.pit_pool()
    miss = fetch(pool + ["SPY", "QQQ", "QLD", "BIL", "^IRX"])
    print("missing after fetch:", miss)
    funds = fund_map(pool)
    ok = [r for r in funds if r.get("ok")]
    print(f"funds mapped {len(funds)}, confirmed {len(ok)}, underlyings {len({r['und'] for r in ok})}")

    P1 = B.Panel([{"und": s, "lev": 1.0, "kind": "spot", "fund": None} for s in pool], start="2017-06-01", syn_cost=1e-4)
    top = top_n_monthly(P1, P1.feature("mom12"), 10)
    want = top & P1.signal(L.sig_swing, trend=200)
    cal = P1.cal

    base, st1 = run(P1, want)
    v = {"1x (live SWING_M)": (base, st1)}
    for c in COSTS:
        v[f"2x always, {c * 1e4:.0f} bp a side"] = run(syn2x_panel(P1, c), want)
    P2 = syn2x_panel(P1, MAIN_COST)
    PR = real_or_1x_panel(P1, funds)
    v["Real 2x fund where one trades, else 1x"] = run(PR, want)

    reg_up = up200(cal)
    reg_rb, sigs = rebound(cal)
    v["2x only while QQQ is above its 200-day"] = switched(P1, P2, want, reg_up)
    v["2x only in the 60 sessions after a bottom signal"] = switched(P1, P2, want, reg_rb)
    v["2x in either of those, else 1x"] = switched(P1, P2, want, reg_up | reg_rb)

    end = str(cal[-1].date())
    periods = [(START, end), (START, "2022-12-31"), (SPLIT, end), ("2026-01-01", end)]
    S = {k: s for k, (s, _) in v.items()}
    save = pd.DataFrame(S)
    save.to_csv(D.CACHE / "swingm_lev_series.csv")

    # regimes labelled by the close BEFORE each return day
    lab_up = pd.Series(reg_up, index=cal).shift(1).fillna(False).astype(bool)
    lab_rb = pd.Series(reg_rb, index=cal).shift(1).fillna(False).astype(bool)

    L_ = ["# SWING_M in 2x funds, and levering up only in an uptrend or after a bottom", "",
          f"Data through {end}. Re-run with `python3 swing_m_lev_test.py` (needs FMP_API_KEY). Ryan, live turns 2026-12-01.", "",
          "**The sleeve:** SWING_M as it runs live: each month the top 10 of the 158-name no-hindsight pool by 12-month return, "
          "each trading RSI(2) / IBS above its own 200-day plus the turn of the month, 10% of the sleeve each. "
          "Only the vehicle changes between rows. Return a year / worst drawdown, net of costs.", "",
          "**Vehicles:** 1x = the stock at 1 bp a side. 2x = a daily-reset 2x fund built from the stock, charged its fee and "
          "financing (1.3% + T-bills + 1.5% a year) and 5 / 15 / 30 bp a side to trade (measured full spreads 2026-11-13: "
          "NVDL 6 bp, TSLL 10, AMDL 22, LITX 41-51, COHX 70-110). Real = the most liquid real 2x fund on that stock trading "
          ">= $2M a day, at its own prices and measured-cost model, else the stock.", "",
          "**Regimes (known at the close they are used):** UP = QQQ closed above its 200-day. AFTER A BOTTOM SIGNAL = the "
          f"{WINDOW} sessions after the bottom watch first read >= {THRESH:.0%} in a QQQ selloff, false signals included "
          "(held-out readings for finished selloffs, the live model for the open one).", "",
          "## 1. The sleeve on its own", "",
          "| Vehicle | 2019-26 | 2019-22 | 2023-26 | 2026 so far | Trades | Avg trade | Worst trade |",
          "|---|---|---|---|---|---|---|---|"]
    for k, (s, st) in v.items():
        c = st_cells(s, periods)
        L_.append(f"| {k} | " + " | ".join(c) + f" | {st['trades']} | {L.fmt_pct(st['avg_trade'], 2)} | {L.fmt_pct(st['worst_trade'], 0)} |")

    # real funds: only meaningful once they exist
    s_r, st_r = v["Real 2x fund where one trades, else 1x"]
    share = real_share(PR, want, s_r[s_r.index >= REAL_START])
    rp = [(REAL_START, end), ("2025-01-01", end)]
    L_ += ["", f"**Real funds only exist from 2022.** From {REAL_START}: "
           f"1x {' , '.join(st_cells(base, rp[:1]))}; real-or-1x {' , '.join(st_cells(s_r, rp[:1]))}; "
           f"synthetic 2x at 15 bp {' , '.join(st_cells(S['2x always, 15 bp a side'], rp[:1]))}. "
           f"From 2025: 1x {st_cells(base, rp[1:])[0]}, real-or-1x {st_cells(s_r, rp[1:])[0]}. "
           f"{share:.0%} of held position-days since {REAL_START} were in a real fund; the rest had no liquid fund and stayed 1x.", ""]
    cnt = {}
    for r in ok:
        cnt.setdefault(r["und"], []).append(r["fund"])
    L_ += [f"Confirmed 2x funds on pool stocks: {sum(len(x) for x in cnt.values())} funds on {len(cnt)} of 158 names.", ""]

    # 2. regimes
    L_ += ["## 2. When does 2x pay? Same sleeve, split by regime (2019-26)", "",
           "Each cell compounds only the days the regime held, annualised; the drawdown is inside those days.", "",
           "| Vehicle | QQQ above 200-day | QQQ below 200-day | 60 sessions after a bottom signal | Everything else |",
           "|---|---|---|---|---|"]
    full = [k for k in v if k.startswith(("1x", "2x always, 15", "Real"))]
    for k in full:
        s = S[k][S[k].index >= START]
        cells = []
        for msk in (lab_up, ~lab_up, lab_rb, ~lab_rb):
            a, d, n = regime_stats(s, msk)
            cells.append(f"{a} / {d} ({n} days)")
        L_.append(f"| {k} | " + " | ".join(cells) + " |")

    # 3. each bottom signal
    L_ += ["", f"## 3. Every bottom signal since 2019 (first reading >= {THRESH:.0%} in a QQQ selloff)", "",
           "\"Low was in\" = the selloff's lowest close had already printed when the signal fired.", "",
           "| Signal date | Reading | Low was in? | QQQ next 60 sessions | SWING_M 1x | SWING_M 2x (15 bp) |", "|---|---|---|---|---|---|"]
    q = D.daily("QQQ")["c"].reindex(cal)
    for sg in sigs:
        t0 = sg["t0"]
        if cal[t0] < pd.Timestamp(START):
            continue
        t1 = min(t0 + WINDOW, len(cal) - 1)
        a, b_ = cal[t0 + 1] if t0 + 1 < len(cal) else cal[t0], cal[t1]
        rq = q.iloc[t1] / q.iloc[t0] - 1
        r1 = (1 + S["1x (live SWING_M)"][(S["1x (live SWING_M)"].index >= a) & (S["1x (live SWING_M)"].index <= b_)]).prod() - 1
        r2 = (1 + S["2x always, 15 bp a side"][(S["2x always, 15 bp a side"].index >= a) & (S["2x always, 15 bp a side"].index <= b_)]).prod() - 1
        tv = "open" if sg["true"] is None else ("yes" if sg["true"] else "**no**")
        note = "" if t1 - t0 >= WINDOW else f" ({t1 - t0} sessions so far)"
        L_.append(f"| {sg['date']} | {sg['p']:.0%} | {tv} | {L.fmt_pct(rq)}{note} | {L.fmt_pct(r1)} | {L.fmt_pct(r2)} |")

    # 4. the account
    Pq = B.Panel([{"und": "QQQ", "lev": 2.0, "kind": "index", "fund": "QLD"}], start="2006-06-01")
    stq = B.run_book(Pq, Pq.signal(L.sig_swing, trend=200), K=1, fresh_only=False, size=1.0, start="2007-06-01")
    swq = pd.Series(stq["r"], index=stq["idx"])
    cash = L.cash_returns()
    L_ += ["", "## 4. In the account (monthly rebalance)", "",
           "BBW and LEVX are left out (their weights sit in T-bills), so these show only what SWING_M's vehicle does to the "
           "account. The account halts new buys at -25%.", "",
           "| Split | SWING_M vehicle | 2019-26 | 2019-22 | 2023-26 | 2026 so far |", "|---|---|---|---|---|---|"]
    for wts, label in (((0.40, 0.30, 0.30), "40 SWING_Q / 30 SWING_M / 30 cash (today's weights)"),
                       ((0.70, 0.30, 0.0), "70 / 30 / 0 (the original tested split)")):
        for k in ("1x (live SWING_M)", "2x always, 15 bp a side", "2x in either of those, else 1x"):
            df = pd.concat([swq.rename("q"), S[k].rename("m"), cash.rename("c")], axis=1, sort=True).dropna()
            df = df[df.index >= START]
            mix = combine(wts, df[["q", "m", "c"]])
            L_.append(f"| {label} | {k} | " + " | ".join(st_cells(mix, periods)) + " |")

    # 5. is it one year, or one window?
    def dd_dates(x):
        eq = (1 + x).cumprod()
        dd = eq / eq.cummax() - 1
        t = dd.idxmin()
        return f"{eq[:t].idxmax().date()} to {t.date()}"
    k1, kb, k2 = "1x (live SWING_M)", "2x only in the 60 sessions after a bottom signal", "2x always, 15 bp a side"
    L_ += ["", "## 5. Robustness: without 2026, since 2022, and without the April 2026 rebound", "",
           "| Vehicle | 2019-25 (no 2026) | 2022-25 | Worst drawdown, 2019-26 |", "|---|---|---|---|"]
    for k in v:
        L_.append(f"| {k} | {st_cells(S[k], [(START, '2025-12-31')])[0]} | {st_cells(S[k], [('2022-01-01', '2025-12-31')])[0]} | "
                  f"{dd_dates(S[k][S[k].index >= START])} |")
    apr = [sg for sg in sigs if sg["date"].startswith("2026-04")]
    if apr:
        t0 = apr[0]["t0"]
        a, b_ = cal[t0 + 1], cal[min(t0 + WINDOW, len(cal) - 1)]
        x = S[kb].copy()
        m = (x.index >= a) & (x.index <= b_)
        x[m] = S[k1][m]
        L_ += ["", f"With the {apr[0]['date']} rebound window held at 1x instead of 2x, \"{kb}\" makes "
               f"{st_cells(x, [(START, end)])[0]} for 2019-26, against {st_cells(S[k1], [(START, end)])[0]} at 1x."]
    (D.CACHE.parent.parent / OUT).write_text("\n".join(L_) + "\n")
    print("\n".join(L_))


if __name__ == "__main__":
    main()
