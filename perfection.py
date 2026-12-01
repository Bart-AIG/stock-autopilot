"""Priced-to-perfection watch: which names are priced for everything to go right, and at what
price a short or a put would be worth a look. Pure functions, no network.

Ryan, live turn 2026-12-01: "Lets develop a scheduled task to identify which stock names are
priced to perfection or beyond. So we can determine price levels to be short or have puts on
them." The job is perfection_watch_run.py; the evidence is perfection_results.md, written by
perfection_backtest.py from the same functions. Spec and rules: docs/perfection-watch.md.

WHAT "PRICED TO PERFECTION" MEANS HERE: five checks, each a yes / no / not measurable.
  history   valued >= 25% above its own 10-year history (valuation.py EXPENSIVE, MED/HIGH
            confidence)
  implied   the growth the price needs is more than the business has shown or analysts expect:
            a reverse DCF on P/FCF (9% cost of equity, 10 years, then 3%) needs free-cash-flow
            growth >= 5 points above the larger of its 5-year revenue CAGR and next year's
            consensus revenue growth. A name with no usable FCF counts if EV/Sales >= 20.
  forward   price >= 10% above the forward target (next fiscal year's consensus x its own 5-year
            multiples, valuation.forward_target), MED/HIGH confidence
  street    price at or above the analysts' consensus 12-month target
  runup     up >= 100% in 12 months, or >= 40% above its 200-day average
            (Greenwood, Shleifer & You 2019: run-ups predict crash risk, not low average returns)
A label needs a VALUATION reason (history or implied); a run-up or a high price vs analysts on
its own is not "priced to perfection".
  BEYOND PERFECTION       valuation reason + (price above the HIGHEST analyst target, or 4+ checks)
  PRICED FOR PERFECTION   valuation reason + 2 or 3 checks
  STRETCHED               one valuation check only

WHAT IT IS NOT: a short or put signal. Expensive stocks keep rising for years. The price levels
(levels()) say WHERE a bet against the name would start to have the trend on its side, and
where it would be wrong. Whether that has paid is measured in perfection_results.md.
"""
from __future__ import annotations

import math
import statistics

R_EQUITY = 0.09           # discount rate for the reverse DCF
G_TERMINAL = 0.03         # growth after year 10
DCF_YEARS = 10
G_BOUNDS = (-0.30, 1.50)  # implied growth is reported inside this range
GROWTH_MARGIN = 5.0       # implied growth must beat the plausible growth by this many points
EV_SALES_EXTREME = 20.0   # no usable FCF: priced for perfection on sales alone at or above this
HISTORY_GAP = -25.0       # valuation.py gap % (negative = above its own history)
FORWARD_GAP = -10.0       # forward-target upside % at or below this
RUNUP_12M = 1.00          # +100% in 12 months
RUNUP_200 = 1.40          # 40% above the 200-day average
KEYS = ("history", "implied", "forward", "street", "runup")
LABELS = ("BEYOND PERFECTION", "PRICED FOR PERFECTION", "STRETCHED", "NONE")


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


# ------------------------------------------------------------------ reverse DCF

def pfcf_at_growth(g: float, r: float = R_EQUITY, gt: float = G_TERMINAL, n: int = DCF_YEARS) -> float:
    """Price / current FCF that a DCF justifies if FCF grows g a year for n years, then gt."""
    pv, f = 0.0, 1.0
    for _ in range(n):
        f *= (1 + g) / (1 + r)
        pv += f
    return pv + f * (1 + gt) / (r - gt)


def implied_growth(pfcf) -> float | None:
    """The yearly FCF growth for 10 years that today's P/FCF prices in (fraction).
    None for a missing or non-positive P/FCF (no FCF to grow)."""
    p = _f(pfcf)
    if p is None or p <= 0:
        return None
    lo, hi = G_BOUNDS
    if p <= pfcf_at_growth(lo):
        return lo
    if p >= pfcf_at_growth(hi):
        return hi
    for _ in range(80):
        mid = (lo + hi) / 2
        if pfcf_at_growth(mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ------------------------------------------------------------------ the five checks

def checks(*, gap_pct=None, gap_conf=None, pfcf=None, ev_sales=None, growth_fwd_pct=None,
           growth_hist_pct=None, fwd_upside_pct=None, fwd_conf=None, street_upside_pct=None,
           price=None, target_high=None, ret_12m=None, ext_200=None) -> dict:
    """Each check is True / False / None (not measurable). Inputs in percent where named _pct,
    ret_12m as a fraction, ext_200 as price / 200-day average."""
    out = {"notes": []}
    gap = _f(gap_pct)
    out["history"] = None if gap is None or gap_conf in (None, "LOW") else gap <= HISTORY_GAP
    if out["history"]:
        out["notes"].append(f"{-gap:.0f}% above its own 10-yr valuation history")

    g = implied_growth(pfcf)
    gf, gh = _f(growth_fwd_pct), _f(growth_hist_pct)
    plaus = max([x for x in (gf, gh) if x is not None], default=None)
    out["implied_growth_pct"] = round(g * 100, 1) if g is not None else None
    out["plausible_growth_pct"] = round(plaus, 1) if plaus is not None else None
    evs = _f(ev_sales)
    if g is not None and plaus is not None:
        out["implied"] = g * 100 >= plaus + GROWTH_MARGIN
        if out["implied"]:
            out["notes"].append(f"price needs {g * 100:.0f}%/yr FCF growth for 10 yrs vs "
                                f"{plaus:.0f}% shown/expected")
    elif g is None and evs is not None:
        out["implied"] = evs >= EV_SALES_EXTREME
        if out["implied"]:
            out["notes"].append(f"{evs:.0f}x sales with no usable free cash flow")
    else:
        out["implied"] = None

    fu = _f(fwd_upside_pct)
    out["forward"] = None if fu is None or fwd_conf in (None, "LOW") else fu <= FORWARD_GAP
    if out["forward"]:
        out["notes"].append(f"{-fu:.0f}% above next year's numbers at its own 5-yr multiples")

    su = _f(street_upside_pct)
    out["street"] = None if su is None else su <= 0
    if out["street"]:
        out["notes"].append(f"{-su:.0f}% above the consensus analyst target")
    p, th = _f(price), _f(target_high)
    out["beyond"] = bool(p and th and p > th)
    if out["beyond"]:
        out["notes"].append(f"above the HIGHEST analyst target ({th:g})")

    r12, ex = _f(ret_12m), _f(ext_200)
    if r12 is None and ex is None:
        out["runup"] = None
    else:
        out["runup"] = bool((r12 is not None and r12 >= RUNUP_12M) or (ex is not None and ex >= RUNUP_200))
        if out["runup"]:
            out["notes"].append("run-up: " + ", ".join(
                s for s in ((f"+{r12:.0%} in 12 months" if r12 is not None and r12 >= RUNUP_12M else ""),
                            (f"{ex - 1:.0%} above its 200-day" if ex is not None and ex >= RUNUP_200 else ""))
                if s))
    out["score"] = sum(1 for k in KEYS if out[k])
    out["measured"] = sum(1 for k in KEYS if out[k] is not None)
    out["label"] = label(out)
    return out


def label(c: dict) -> str:
    val = bool(c.get("history") or c.get("implied"))
    if not val:
        return "NONE"
    s = sum(1 for k in KEYS if c.get(k))
    if c.get("beyond") or s >= 4:
        return "BEYOND PERFECTION"
    if s >= 2:
        return "PRICED FOR PERFECTION"
    return "STRETCHED"


def rank(lbl: str) -> int:
    return LABELS.index(lbl) if lbl in LABELS else len(LABELS)


# ------------------------------------------------------------------ trend and price levels

def sma(xs, n):
    return sum(xs[-n:]) / n if len(xs) >= n else None


def trend(closes: list[float]) -> dict | None:
    """Trend state from daily closes (oldest first, the last one may be a live price).
    INTACT    above a rising 50-day: no bet against it
    STALLING  above the 50-day but the 50-day has turned down
    CRACKING  below the 50-day, above the 200-day: the turn this watch waits for
    BROKEN    below the 200-day: the move is under way; late for a new bet"""
    if len(closes) < 200:
        return None
    c = closes[-1]
    s50, s200 = sma(closes, 50), sma(closes, 200)
    s50_prev = sum(closes[-55:-5]) / 50
    if c < s200:
        state = "BROKEN"
    elif c < s50:
        state = "CRACKING"
    elif s50 < s50_prev:
        state = "STALLING"
    else:
        state = "INTACT"
    above = sum(1 for j in range(len(closes) - 21, len(closes) - 1)
                if closes[j] >= sum(closes[j - 49:j + 1]) / 50)
    return {"close": c, "sma50": s50, "sma200": s200, "sma50_rising": s50 >= s50_prev,
            "above50_20": above,
            "low20": min(closes[-21:-1]), "high20": max(closes[-20:]), "high60": max(closes[-60:]),
            "ret_12m": c / closes[-253] - 1 if len(closes) >= 253 else None,
            "ext_200": c / s200, "off_high60_pct": (c / max(closes[-60:]) - 1) * 100,
            "state": state}


def levels(t: dict, *, fair=None, street_target=None, fwd_target=None) -> dict:
    """The price levels for a bet against a name, from its trend() and its valuation targets.
      trigger       a CLOSE below this (the 50-day average) is when the trend turns
      trigger_alt   a close below the lowest close of the prior 20 sessions (earlier, noisier)
      invalidation  a close back above the 20-session high: the bet is wrong, step aside
      objectives    the 200-day average, then the targets below today's price, nearest first"""
    c = t["close"]
    obj = []
    for name, v in (("200-day", t["sma200"]), ("analyst consensus", _f(street_target)),
                    ("forward target", _f(fwd_target)), ("own-history fair value", _f(fair))):
        if v and v < c:
            obj.append({"name": name, "price": round(v, 2), "pct": round((v / c - 1) * 100, 1)})
    obj.sort(key=lambda o: -o["price"])
    return {"trigger": round(t["sma50"], 2), "trigger_pct": round((t["sma50"] / c - 1) * 100, 1),
            "trigger_alt": round(t["low20"], 2), "trigger_alt_pct": round((t["low20"] / c - 1) * 100, 1),
            "invalidation": round(t["high20"], 2), "invalidation_pct": round((t["high20"] / c - 1) * 100, 1),
            "objectives": obj}


# ------------------------------------------------------------------ the put (set 2026-12-01)
# Ryan, live turn 2026-12-01: "make it more simple so when i see it i know exactly what price
# to watch and what put option to buy". One rule set, the same in perfection_card.py (live)
# and perfection_backtest.py (the "card rules" table):
#   BUY      the session after a name CLOSES below its 50-day for the first time after an
#            uptrend (15+ of the prior 20 closes above it), while still above its 200-day.
#   CONTRACT the listed expiry 60-110 days out closest to 90 (third Fridays preferred), the
#            strike nearest 5% below the 50-day, bid/ask spread <= 10% of mid, open interest
#            >= 100. Max loss = what you pay.
#   SELL     the first of: a CLOSE above the 20-session high at the signal (wrong); a close at
#            or below the target, the lower of the 200-day and 10% under the 50-day (right);
#            30 days before expiry (time).
EXPIRY_DAYS = (60, 110)
EXPIRY_IDEAL = 90
STRIKE_BELOW = 0.95
TARGET_MIN_DROP = 0.90
SELL_DAYS_BEFORE_EXPIRY = 30
MAX_SPREAD = 0.10
MIN_OI = 100
MIN_ABOVE50 = 15


def is_monthly(d: str) -> bool:
    """Third Friday (or the Thursday before it, for a holiday) of its month."""
    from datetime import date as _d
    x = _d.fromisoformat(d)
    return (x.weekday() == 4 and 15 <= x.day <= 21) or (x.weekday() == 3 and 14 <= x.day <= 20)


def pick_expiry(expirations, today: str) -> str | None:
    """The expiry for a new put: 60-110 days out, closest to 90, monthlies first."""
    from datetime import date as _d
    t = _d.fromisoformat(today)
    ok = []
    for e in expirations:
        days = (_d.fromisoformat(e) - t).days
        if EXPIRY_DAYS[0] <= days <= EXPIRY_DAYS[1]:
            ok.append((0 if is_monthly(e) else 1, abs(days - EXPIRY_IDEAL), e))
    return min(ok)[2] if ok else None


def target_strike(trigger: float) -> float:
    return round(trigger * STRIKE_BELOW, 2)


def put_levels(trigger: float, sma200: float, high20: float, expiry: str) -> dict:
    """The three sell rules, as prices and a date, fixed at the signal."""
    from datetime import date as _d, timedelta as _td
    return {"stop": round(high20, 2),
            "target": round(min(sma200, trigger * TARGET_MIN_DROP), 2),
            "sell_by": (_d.fromisoformat(expiry) - _td(days=SELL_DAYS_BEFORE_EXPIRY)).isoformat()}


def pick_put(quotes: list[dict], strike_goal: float) -> dict:
    """quotes: [{strike, bid, ask, open_interest, delta, instrument_id?}] for one expiry.
    Returns the liquid contract nearest strike_goal, or {"error": why}."""
    rows, bad = [], []
    for q in quotes:
        k, b, a = _f(q.get("strike")), _f(q.get("bid")), _f(q.get("ask"))
        oi = _f(q.get("open_interest")) or 0
        if not k or not a or b is None or b <= 0 or a < b:
            bad.append(f"{k:g} no bid" if k else "a strike with no quote")
            continue
        mid = (a + b) / 2
        spread = (a - b) / mid
        if spread > MAX_SPREAD or oi < MIN_OI:
            bad.append(f"{k:g} spread {spread:.0%} / OI {oi:.0f}")
            continue
        rows.append((abs(k - strike_goal), k, {"strike": k, "bid": b, "ask": a, "mid": round(mid, 2),
                                                "spread_pct": round(spread * 100, 1), "open_interest": int(oi),
                                                "delta": _f(q.get("delta")), "cost": round(round(mid, 2) * 100),
                                                "instrument_id": q.get("instrument_id")}))
    if not rows:
        return {"error": "no liquid put near the target strike (" + "; ".join(bad[:4]) + ")"}
    return min(rows, key=lambda r: (r[0], -r[1]))[2]


def fresh_break(prev_close, prev_sma50, close, sma50, sma200, above50_20) -> bool:
    """The BUY signal: today's close is the first one below the 50-day after an uptrend,
    and the name is still above its 200-day (not late)."""
    vals = [_f(x) for x in (prev_close, prev_sma50, close, sma50, sma200)]
    if None in vals:
        return False
    pc, ps, c, s50, s200 = vals
    return pc >= ps and c < s50 and c >= s200 and (above50_20 or 0) >= MIN_ABOVE50


def put_check(close, levels: dict, today: str) -> str:
    """A held put against its sell rules: 'stop' | 'target' | 'time' | 'hold'."""
    c = _f(close)
    if c is not None and levels.get("stop") and c > levels["stop"]:
        return "stop"
    if c is not None and levels.get("target") and c <= levels["target"]:
        return "target"
    if levels.get("sell_by") and today >= levels["sell_by"]:
        return "time"
    return "hold"


# ------------------------------------------------------------------ growth inputs

def revenue_cagr_pct(income: list[dict], years: int = 5) -> float | None:
    """Trailing revenue CAGR (percent) from annual income statements (any order)."""
    rows = sorted((r for r in income if _f(r.get("revenue")) and r.get("fiscalYear")),
                  key=lambda r: str(r["fiscalYear"]))
    if len(rows) < years + 1:
        return None
    a, b = _f(rows[-years - 1]["revenue"]), _f(rows[-1]["revenue"])
    if not a or a <= 0 or not b or b <= 0:
        return None
    return ((b / a) ** (1 / years) - 1) * 100


# ------------------------------------------------------------------ what to push

def events(prev: dict, cur: dict, *, final: bool) -> list[dict]:
    """Changes worth a push between the last pushed state and this reading.
    prev / cur: {sym: {"label", "state", "below_trigger": bool}}. A trigger counts on a
    CLOSE (final=True); a live price below the trigger is a heads-up, once per name per day
    (the caller dedupes)."""
    out = []
    for s, c in cur.items():
        p = prev.get(s) or {}
        lbl, plbl = c.get("label"), p.get("label", "NONE")
        if rank(lbl) <= 1 and rank(lbl) < rank(plbl):
            out.append({"sym": s, "kind": "listed", "text": f"{s} now {lbl}"})
        if rank(lbl) <= 1 and c.get("below_trigger") and not p.get("below_trigger"):
            out.append({"sym": s, "kind": "trigger" if final else "heads_up",
                        "text": f"{s} {'closed' if final else 'trading'} below its 50-day "
                                f"({c.get('trigger')}): the trend has turned on a {lbl} name"})
        if rank(plbl) <= 1 and rank(lbl) > 1:
            out.append({"sym": s, "kind": "delisted", "text": f"{s} no longer {plbl} (now {lbl})"})
    return out


def mean_t(xs: list[float]) -> tuple[float | None, float | None]:
    """Mean and t-statistic of a sample (None when n < 3)."""
    xs = [x for x in xs if x is not None]
    if len(xs) < 3:
        return (statistics.mean(xs) if xs else None), None
    m, sd = statistics.mean(xs), statistics.stdev(xs)
    return m, (m / (sd / math.sqrt(len(xs))) if sd > 0 else None)
