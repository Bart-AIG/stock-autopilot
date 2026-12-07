"""Analyst-style 12-month price targets and BUY PRICES (Ryan, live turn 2026-12-07:
"Let's do more research on a real target, how a real analyst would determine it").

How a sell-side analyst sets a 12-month target, and what this module copies:

1. EARNINGS AT THE TARGET DATE. Target = multiple x the earnings of the 12 months
   that END at the target date (today + 12 months), time-weighted across fiscal
   years from the consensus estimates. Pairing a trailing multiple history with
   trailing earnings at the target date keeps the two consistent.
2. GAAP vs ADJUSTED. Street EPS is adjusted (non-GAAP); FMP's P/E history is GAAP.
   For SBC- or amortization-heavy names (AVGO, NOW, CDNS ...) GAAP P/E x adjusted
   EPS overstates the target by 20-100%. Each past year's P/E is restated on the
   adjusted basis (price / that year's consensus EPS) where estimates exist, and
   the latest adjusted/GAAP ratio is used for older years.
3. A JUSTIFIED MULTIPLE. Base = the lower of the 5- and 10-year median multiple
   (2020-21 multiples were set at near-zero rates; the 10-year Treasury now sits
   near 5%). Bear = the 10-year 25th percentile, bull = the 75th percentile.
4. SCENARIOS. Bear = the low EPS estimate x the bear multiple; bull = the high
   estimate x the bull multiple. Cyclicals and miners are valued on EV/EBITDA and,
   when margins sit at a peak (>= 1.4x their 10-yr median), the base averages the
   consensus with mid-cycle (median-margin) EBITDA and the bear uses mid-cycle.
5. CROSS-CHECKS, not inputs. An earnings-power DCF at today's 10-year yield + beta x
   ERP, and the Street's consensus target. Disagreements are flagged.
6. THE BUY PRICE. A buy-side analyst buys when the expected return clears a hurdle
   AND the downside is small next to the upside:
     hurdle      = cost of equity (rf + beta x ERP) + 5 pts, at least 12%
     buy price   = min(base / (1 + hurdle), (base + 2 x bear) / 3)
   the second term is the price at which reward:risk to base vs bear is 2:1.

Pure functions; inputs are the raw FMP pieces target_fetch.py saves. Advisory only:
a target is a research input, never an order, and every name still needs the
HARD RULE 7 news/thesis check.
"""
from __future__ import annotations

import json
import math
import statistics
from datetime import date, timedelta
from pathlib import Path

ERP = 0.045            # equity risk premium (Damodaran's implied ERP has run ~4-5% since 2023)
HURDLE_ADD = 0.05      # margin over the cost of equity for estimate error
HURDLE_MIN = 0.12
RR_MIN = 2.0           # reward:risk to base vs bear at the buy price
PEAK_MARGIN = 1.4      # EBITDA margin vs 10-yr median that marks a cyclical peak
TERM_G = 0.03          # DCF terminal growth
G1_CAP = 0.25          # DCF stage-1 growth cap
BETA_RANGE = (0.6, 2.0)
PE_RANGE = (3.0, 150.0)
EV_RANGE = (2.0, 80.0)

EBITDA_SECTORS = {"Energy", "Basic Materials"}
EBITDA_SYMBOLS = {"MU", "COHR", "PAC", "WES", "AM"}   # memory, optics, airport, midstream


def _num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _first(x):
    return x[0] if isinstance(x, list) and x and isinstance(x[0], dict) else {}


def _rows(x):
    return [r for r in x if isinstance(r, dict)] if isinstance(x, list) else []


def _d(s):
    try:
        return date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


def pct(vals, q):
    """Linear-interpolated percentile (q in 0..1) of a non-empty list."""
    v = sorted(vals)
    if len(v) == 1:
        return v[0]
    i = q * (len(v) - 1)
    lo, hi = math.floor(i), math.ceil(i)
    return v[lo] + (v[hi] - v[lo]) * (i - lo)


# ---------------------------------------------------------------------------
# Earnings at the target date
# ---------------------------------------------------------------------------

def window_value(fy_values: dict, start: date, end: date):
    """Time-weight fiscal-year values {fy_end_date: value} over (start, end].
    Each fiscal year covers the 365 days to its end date. None unless the
    window is at least 75% covered."""
    got, w = 0.0, 0.0
    span = (end - start).days
    for fy_end, val in fy_values.items():
        if val is None:
            continue
        fy_start = fy_end - timedelta(days=365)
        ov = (min(end, fy_end) - max(start, fy_start)).days
        if ov > 0:
            got += val * ov
            w += ov
    if span <= 0 or w < 0.75 * span:
        return None
    return got / w


def est_series(estimates, field: str) -> dict:
    out = {}
    for r in _rows(estimates):
        d = _d(r.get("date"))
        v = _num(r.get(field))
        if d and v is not None:
            out[d] = v
    return out


def target_window(today: date, months: int = 12):
    end = today + timedelta(days=round(months * 365 / 12))
    return end - timedelta(days=365), end


# ---------------------------------------------------------------------------
# Multiple history
# ---------------------------------------------------------------------------

def gaap_eps_by_fy(income) -> dict:
    out = {}
    for r in _rows(income):
        d = _d(r.get("date"))
        v = _num(r.get("epsDiluted", r.get("epsdiluted", r.get("eps"))))
        if d and v is not None:
            out[d] = v
    return out


def adj_ratio(estimates, income, today: date):
    """Median of (consensus EPS / GAAP diluted EPS) over the last 3 completed fiscal
    years where both are positive. 1.0 when unknown."""
    est = est_series(estimates, "epsAvg")
    gaap = gaap_eps_by_fy(income)
    ks = []
    for d in sorted(gaap, reverse=True):
        if d > today or len(ks) >= 3:
            continue
        e = next((v for k, v in est.items() if abs((k - d).days) <= 20), None)
        g = gaap[d]
        if e and g and e > 0 and g > 0:
            ks.append(e / g)
    if not ks:
        return 1.0
    k = statistics.median(ks)
    return k if 0.8 <= k <= 4.0 else 1.0


def pe_history(ratios, estimates, income, today: date):
    """Adjusted-basis P/E by fiscal year: price at FY end / that year's consensus EPS
    when known, else GAAP P/E / the latest adjusted ratio."""
    k = adj_ratio(estimates, income, today)
    est = est_series(estimates, "epsAvg")
    gaap = gaap_eps_by_fy(income)
    out = {}
    for r in _rows(ratios):
        d = _d(r.get("date"))
        pe = _num(r.get("priceToEarningsRatio", r.get("priceEarningsRatio")))
        if not d or d > today or pe is None or pe <= 0:
            continue
        g = gaap.get(d)
        e = next((v for kk, v in est.items() if abs((kk - d).days) <= 20), None)
        if g and g > 0 and e and e > 0:
            adj = pe * g / e
        else:
            adj = pe / k
        if PE_RANGE[0] <= adj <= PE_RANGE[1]:
            out[d] = adj
    return out, k


def ev_ebitda_history(ratios, key_metrics, today: date):
    out = {}
    for r in _rows(key_metrics) + _rows(ratios):
        d = _d(r.get("date"))
        v = _num(r.get("evToEBITDA", r.get("enterpriseValueMultiple")))
        if d and d <= today and v is not None and EV_RANGE[0] <= v <= EV_RANGE[1]:
            out.setdefault(d, v)
    return out


def multiples(hist: dict, today: date):
    """Base / bear / bull multiples from a {fy_end: multiple} history."""
    vals10 = [v for d, v in hist.items() if (today - d).days <= 3653 + 200]
    vals5 = [v for d, v in hist.items() if (today - d).days <= 1826 + 200]
    if len(vals10) < 4:
        return None
    m10 = statistics.median(vals10)
    m5 = statistics.median(vals5) if len(vals5) >= 3 else m10
    return {"base": min(m5, m10), "median_5y": round(m5, 2), "median_10y": round(m10, 2),
            "bear": pct(vals10, 0.25), "bull": pct(vals10, 0.75), "n": len(vals10)}


# ---------------------------------------------------------------------------
# Balance sheet helpers
# ---------------------------------------------------------------------------

def net_debt(balance):
    b = _first(balance)
    nd = _num(b.get("netDebt"))
    if nd is None:
        debt = _num(b.get("totalDebt")) or 0.0
        cash = _num(b.get("cashAndShortTermInvestments")) or _num(b.get("cashAndCashEquivalents")) or 0.0
        nd = debt - cash
    mi = _num(b.get("minorityInterest")) or 0.0
    return nd + mi


def shares(profile, income):
    p = _first(profile)
    mcap, price = _num(p.get("marketCap", p.get("mktCap"))), _num(p.get("price"))
    if mcap and price:
        return mcap / price
    inc = _first(income)
    return _num(inc.get("weightedAverageShsOutDil"))


# ---------------------------------------------------------------------------
# Valuation
# ---------------------------------------------------------------------------

def cost_of_equity(beta, rf):
    b = min(max(beta if beta is not None else 1.0, BETA_RANGE[0]), BETA_RANGE[1])
    return rf + b * ERP, b


def dcf_value(eps_next, g1, ke, conv=1.0, years=10):
    """Earnings-power DCF per share today: owner earnings = EPS x conv, growing g1
    for 5 years, fading linearly to TERM_G by year 10, then a Gordon terminal."""
    if eps_next is None or eps_next <= 0 or ke <= TERM_G + 0.01:
        return None
    g1 = min(max(g1, 0.0), G1_CAP)
    cf, pv = eps_next * conv, 0.0
    for t in range(1, years + 1):
        if t > 1:
            g = g1 if t <= 5 else g1 + (TERM_G - g1) * (t - 5) / (years - 5)
            cf *= 1 + g
        pv += cf / (1 + ke) ** t
    tv = cf * (1 + TERM_G) / (ke - TERM_G)
    return pv + tv / (1 + ke) ** years


def fcf_conversion(cash_flow, income):
    """Median FCF / net income over up to 10 years, clamped to [0.6, 1.1]."""
    ni = {}
    for r in _rows(income):
        d, v = _d(r.get("date")), _num(r.get("netIncome"))
        if d and v:
            ni[d] = v
    rs = []
    for r in _rows(cash_flow):
        d, f = _d(r.get("date")), _num(r.get("freeCashFlow"))
        if d in ni and f is not None and ni[d] > 0:
            rs.append(f / ni[d])
    if len(rs) < 3:
        return 0.9
    return min(max(statistics.median(rs), 0.6), 1.1)


def ebitda_margin_history(income, today):
    out = []
    for r in _rows(income):
        d = _d(r.get("date"))
        e, rev = _num(r.get("ebitda")), _num(r.get("revenue"))
        if d and d <= today and e is not None and rev and rev > 0:
            out.append(e / rev)
    return out


def use_ebitda(sym, sector, pe_hist):
    if sym in EBITDA_SYMBOLS or sector in EBITDA_SECTORS:
        return True
    return len(pe_hist) < 4


def target(rec: dict, rf: float, today: date, price: float | None = None) -> dict:
    """One symbol's analyst-style target. rec = target_fetch.py output."""
    sym = rec.get("symbol")
    prof = _first(rec.get("profile"))
    price = price or _num(prof.get("price"))
    sector = prof.get("sector")
    est, inc = rec.get("estimates"), rec.get("income")
    out = {"symbol": sym, "price": price, "sector": sector, "industry": prof.get("industry"),
           "flags": []}
    if not price or not prof:
        out["flags"].append("no profile / price")
        return out
    start, end = target_window(today)
    out["target_date"] = end.isoformat()
    ke, beta = cost_of_equity(_num(prof.get("beta")), rf)
    hurdle = max(HURDLE_MIN, ke + HURDLE_ADD)
    out.update(beta=round(beta, 2), cost_of_equity=round(ke, 4), hurdle=round(hurdle, 4))

    pe_hist, k = pe_history(rec.get("ratios"), est, inc, today)
    eps = {f: window_value(est_series(est, f), start, end) for f in ("epsAvg", "epsLow", "epsHigh")}
    method = "EV/EBITDA" if use_ebitda(sym, sector, pe_hist) else "P/E"
    out["method"] = method
    out["adj_to_gaap"] = round(k, 2)

    base = bear = bull = None
    if method == "P/E":
        m = multiples(pe_hist, today)
        e = eps["epsAvg"]
        if m and e and e > 0:
            lo = eps["epsLow"] if eps["epsLow"] and eps["epsLow"] > 0 else e * 0.85
            hi = eps["epsHigh"] if eps["epsHigh"] and eps["epsHigh"] > e else e * 1.10
            base, bear, bull = e * m["base"], lo * m["bear"], hi * m["bull"]
            out.update(eps_target=round(e, 3), eps_low=round(lo, 3), eps_high=round(hi, 3),
                       mult=m, fwd_pe_now=round(price / e, 1))
            if k > 1.15:
                out["flags"].append(f"Street EPS runs {k:.2f}x GAAP; history restated")
        else:
            method = "EV/EBITDA"
            out["method"] = method
            out["flags"].append("P/E history or EPS estimate missing; fell back to EV/EBITDA")
    if method == "EV/EBITDA":
        hist = ev_ebitda_history(rec.get("ratios"), rec.get("key_metrics"), today)
        m = multiples(hist, today)
        ebitda = window_value(est_series(est, "ebitdaAvg"), start, end)
        rev = window_value(est_series(est, "revenueAvg"), start, end)
        nd, sh = net_debt(rec.get("balance")), shares(rec.get("profile"), inc)
        if m and ebitda and ebitda > 0 and sh:
            norm = None
            mh = ebitda_margin_history(inc, today)
            if rev and len(mh) >= 5:
                med = statistics.median(mh)
                if med > 0 and ebitda / rev >= PEAK_MARGIN * med:
                    norm = rev * med
                    out["flags"].append(f"peak margins: {ebitda / rev:.0%} vs 10-yr median {med:.0%}; "
                                        "base blends in mid-cycle EBITDA")
            base_e = (ebitda + norm) / 2 if norm else ebitda
            bear_e = norm if norm else ebitda * 0.85
            ps = lambda ev: (ev - nd) / sh  # noqa: E731
            base, bear, bull = ps(base_e * m["base"]), ps(bear_e * m["bear"]), ps(ebitda * 1.1 * m["bull"])
            out.update(ebitda_target=round(ebitda), mult=m,
                       ev_ebitda_now=round((price * sh + nd) / ebitda, 1))
        else:
            out["flags"].append("not enough history or estimates for a target")
            return out

    if bear is not None and base is not None and bear > base:
        bear = base * 0.85
    out["base"], out["bear"], out["bull"] = (round(x, 2) if x else x for x in (base, bear, bull))
    if not base or base <= 0:
        out["flags"].append("base target not positive")
        return out
    bear = max(bear or 0.0, 0.0)
    out["prob_weighted"] = round(0.25 * bear + 0.5 * base + 0.25 * (bull or base), 2)

    # Cross-checks
    e1 = window_value(est_series(est, "epsAvg"), today - timedelta(days=0), today + timedelta(days=365))
    ser = sorted(est_series(est, "epsAvg").items())
    fut = [(d, v) for d, v in ser if d > today]
    g1 = None
    if len(fut) >= 2 and fut[0][1] > 0 and fut[-1][1] > 0:
        yrs = max((fut[-1][0] - fut[0][0]).days / 365, 1)
        g1 = (fut[-1][1] / fut[0][1]) ** (1 / yrs) - 1
    dcf = dcf_value(e1, g1 if g1 is not None else 0.05, ke,
                    fcf_conversion(rec.get("cash_flow"), inc)) if method == "P/E" else None
    if dcf:
        dcf12 = dcf * (1 + ke)
        out["dcf_12m"] = round(dcf12, 2)
        out["eps_cagr"] = round(g1, 3) if g1 is not None else None
        if dcf12 < 0.7 * base:
            out["flags"].append("DCF at today's rates is 30%+ below the multiple-based target")
    pc = _first(rec.get("pt_consensus"))
    street = _num(pc.get("targetConsensus")) or _num(pc.get("targetMedian"))
    if street:
        out["street"] = round(street, 2)
        out["street_high"], out["street_low"] = _num(pc.get("targetHigh")), _num(pc.get("targetLow"))
        if abs(base / street - 1) > 0.25:
            out["flags"].append(f"base differs from the Street by {base / street - 1:+.0%}")

    # The buy price
    buy_ret = base / (1 + hurdle)
    buy_rr = (base + RR_MIN * bear) / (1 + RR_MIN)
    buy = min(buy_ret, buy_rr)
    out["buy_price"] = round(buy, 2)
    out["buy_binding"] = "required return" if buy_ret <= buy_rr else "2:1 reward:risk"
    out["upside_base"] = round(base / price - 1, 4)
    out["downside_bear"] = round(bear / price - 1, 4)
    up, dn = base - price, price - bear
    out["reward_risk"] = round(up / dn, 2) if dn > 0 else None
    out["status"] = status(price, buy, bear, base)
    return out


def status(price, buy, bear, base):
    if price <= bear:
        return "BELOW BEAR CASE: cheap or broken, check the thesis"
    if price <= buy:
        return "AT/BELOW BUY PRICE"
    if price <= buy * 1.10:
        return "NEAR: within 10% of the buy price"
    if price >= base:
        return "ABOVE BASE TARGET: no margin of safety"
    return "WAIT"


def latest_rf(path: Path) -> float:
    """Last 10-yr Treasury yield (decimal) from FRED's DGS10 csv; 0.049 if unreadable."""
    try:
        lines = path.read_text().strip().splitlines()[1:]
        for ln in reversed(lines):
            v = _num(ln.split(",")[1])
            if v:
                return v / 100
    except (OSError, IndexError):
        pass
    return 0.049


def run(data_dir: Path, today: date, prices: dict | None = None) -> dict:
    rf = latest_rf(data_dir / "DGS10.csv")
    out = {"asof": today.isoformat(), "rf": rf, "erp": ERP, "rows": {}}
    for f in sorted(data_dir.glob("*.json")):
        rec = json.loads(f.read_text())
        s = rec.get("symbol")
        out["rows"][s] = target(rec, rf, today, (prices or {}).get(s))
    return out


if __name__ == "__main__":
    import sys
    r = run(Path("data/targets"), date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today())
    print(json.dumps(r, indent=1)[:4000])


def _m(x):
    return f"${x:,.2f}" if isinstance(x, (int, float)) else "—"


def report_md(res: dict, lists: dict) -> str:
    """Markdown table, best opportunities first (price vs buy price)."""
    rows = [r for r in res["rows"].values() if r.get("buy_price")]
    rows.sort(key=lambda r: r["price"] / r["buy_price"])
    tag = lambda s: "/".join(k for k, v in lists.items() if s in v)  # noqa: E731
    out = [f"# Analyst-style targets and buy prices, {res['asof']}", "",
           f"10-yr Treasury {res['rf']:.2%}, equity risk premium {res['erp']:.1%}. "
           "Target date = 12 months out. Buy price = min(base / (1 + hurdle), (base + 2 x bear) / 3).", "",
           "| Name | List | Price | Buy price | vs buy | Base 12-mo | Bear | Bull | Street | Up/down | R:R | Method | Status |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(
            f"| {r['symbol']} | {tag(r['symbol'])} | {_m(r['price'])} | **{_m(r['buy_price'])}** | "
            f"{r['price'] / r['buy_price'] - 1:+.0%} | {_m(r['base'])} | {_m(r['bear'])} | {_m(r['bull'])} | "
            f"{_m(r.get('street'))} | {r['upside_base']:+.0%} / {r['downside_bear']:+.0%} | "
            f"{r['reward_risk'] if r['reward_risk'] is not None else '—'} | {r['method']} | {r['status']} |")
    out += ["", "## Flags", ""]
    for s, r in sorted(res["rows"].items()):
        if r.get("flags"):
            out.append(f"- **{s}**: " + "; ".join(r["flags"]))
    return "\n".join(out) + "\n"
