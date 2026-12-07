"""Option scout engine: our own probability for an option play, and a ranking of plays by edge.

Ryan, live turn 2026-12-07: "a scheduled task that looks for opportunities in option plays ... a
broad comprehensive search ... looking for all and any opportunities that have a high probability
of doing well. You may have to determine your own algorithm on which plays have high probability or
the probability itself as I wouldn't depend on the probability given in Robinhood or other sources."

Pure functions, no network. Spec and evidence: docs/option-scout.md. Fitted parameters:
option_scout_model.json (written by option_scout_backtest.py, never by hand).

THE PROBABILITY (ours, not the broker's):
  1. Volatility forecast for the holding period: a blend of three variance estimates computed from
     the stock's own daily closes (EWMA lambda 0.94, the last 3 months, the last year), with the
     blend weights fitted per horizon on 2010-2018 and checked on 2019-2026. Earnings-reaction days
     are left out of the base variance.
  2. Shape: the log return to expiry = forecast vol x sqrt(days) x Z, where Z is drawn from the
     pooled, out-of-sample distribution of standardized returns of hundreds of stocks over the same
     horizon. Z carries the real fat tails and the real average drift; nothing is assumed normal.
  3. Earnings: when the expiry spans a report, a jump is added, drawn from that stock's own past
     earnings reactions (each re-scaled to today's volatility), or the pooled reactions when it has
     fewer than 4.
  The result is a set of equally weighted terminal prices. Every play is priced against that set:
  expected profit after costs, chance of profit, chance of the maximum loss.

WHAT COUNTS AS A GOOD PLAY: positive expected profit after costs that SURVIVES a stressed model
(volatility 25% higher, 20% lower, or no upward drift, whichever hurts the play), a model chance of profit of at
least MIN_POP, and a liquid contract. Ranked by that worst-case expected profit per dollar at risk.
"""
from __future__ import annotations

import bisect
import math
from datetime import date

import numpy as np

TRADING_DAYS = 252
EWMA_LAMBDA = 0.94
FEE_PER_CONTRACT = 0.04          # regulatory fees per contract, measured 2026-11-13 (SPY)
FILL_FRACTION = 0.5              # we pay half of the half-spread on top of mid (limit order at mid,
                                 # improved toward the touch if it does not fill)
STRESS = ((0.80, False), (1.25, False), (1.0, True))
                                 # (volatility multiplier, drift removed): the edge must survive
                                 # 20% less and 25% more volatility, and no upward drift at all
MIN_POP = 0.60                   # "high probability": our chance of a profit at expiry
MAX_POP = 0.95                   # and no higher: past 95% the play is decided in the far tail, where
                                 # the model is blind (its shape ends at 1 in 400). On real SPY puts
                                 # 2017-26 sales it rated 85-95% ended in the money 12.3% of the time
                                 # (it said 12.2%); 95-99%: 4.3% (it said 3.1%); 99%+: 3.2% (it said
                                 # 0.7%), an average LOSS of $78 a put (option_scout_results.md, 3b)
MIN_DTE, MAX_DTE = 14, 70        # no 0-1 DTE (banned); nothing so long the forecast is stale
MAX_SPREAD_PCT = 0.10            # bid/ask spread as a share of mid, per leg
MIN_OI = 100                     # open interest per leg
MIN_BID = 0.05                   # a leg we sell must have a real bid
MIN_EARN_EVENTS = 4              # own earnings reactions needed before we trust them over the pool


# ------------------------------------------------------------------ volatility

def log_returns(closes: list[float]) -> list[float]:
    return [math.log(closes[i] / closes[i - 1]) for i in range(1, len(closes))
            if closes[i] > 0 and closes[i - 1] > 0]


def _clean(rets: list[float], skip: set[int] | None) -> list[float]:
    return [r for i, r in enumerate(rets) if not skip or i not in skip]


def variance_inputs(rets: list[float], skip: set[int] | None = None) -> dict | None:
    """The three variance estimates at the end of `rets` (daily variance units). `skip` holds
    indexes of returns to leave out (earnings reactions). Needs a year of returns."""
    r = _clean(rets, skip)
    if len(r) < 200:
        return None
    seed = sum(x * x for x in r[:60]) / 60
    v = seed
    for x in r[60:]:
        v = EWMA_LAMBDA * v + (1 - EWMA_LAMBDA) * x * x
    last = r[-252:]
    return {"ewma": v,
            "m3": sum(x * x for x in r[-63:]) / len(r[-63:]),
            "y1": sum(x * x for x in last) / len(last)}


def _weights(model: dict, h: int) -> dict:
    """Blend weights for horizon h, interpolated between the fitted horizons."""
    table = model["vol"]["weights"]                     # {"10": {"ewma":..,"m3":..,"y1":..}, ...}
    hs = sorted(int(k) for k in table)
    if h <= hs[0]:
        return table[str(hs[0])]
    if h >= hs[-1]:
        return table[str(hs[-1])]
    j = bisect.bisect_left(hs, h)
    a, b = hs[j - 1], hs[j]
    t = (h - a) / (b - a)
    wa, wb = table[str(a)], table[str(b)]
    return {k: (1 - t) * wa[k] + t * wb[k] for k in wa}


def daily_sigma(vi: dict, h: int, model: dict) -> float:
    w = _weights(model, h)
    return math.sqrt(max(1e-12, sum(w[k] * vi[k] for k in ("ewma", "m3", "y1"))))


# ------------------------------------------------------------------ setup state

def rsi(closes: list[float], period: int = 2) -> float | None:
    """Wilder RSI, identical to analyze.compute_rsi (the sleeves' definition)."""
    if len(closes) < period + 1:
        return None
    g = [max(closes[i] - closes[i - 1], 0.0) for i in range(1, period + 1)]
    l_ = [max(closes[i - 1] - closes[i], 0.0) for i in range(1, period + 1)]
    ag, al = sum(g) / period, sum(l_) / period
    for i in range(period + 1, len(closes)):
        d = closes[i] - closes[i - 1]
        ag = (ag * (period - 1) + max(d, 0.0)) / period
        al = (al * (period - 1) + max(-d, 0.0)) / period
    if al == 0:
        return 100.0
    return round(100 - 100 / (1 + ag / al), 1)


def setup_state(closes: list[float]) -> str:
    """'dip' = RSI(2) below 10 while the close is above its 200-day average: the swing sleeves'
    tested entry (CLAUDE.md, SLEEVE PROCESS). Otherwise 'none'."""
    if len(closes) < 200:
        return "none"
    r2 = rsi(closes[-60:], 2)
    sma = sum(closes[-200:]) / 200
    return "dip" if (r2 is not None and r2 < 10 and closes[-1] > sma) else "none"


# ------------------------------------------------------------------ shape and samples

def _shape(model: dict, h: int, state: str = "none") -> list[float]:
    """Pooled standardized-return quantiles for horizon h (nearest fitted horizon). A 'dip' uses
    the shape fitted on dip windows only, when the model has one."""
    table = model["shape"]["quantiles"]                 # {"10": [q...], "21": [...], ...}
    if state == "dip" and model["shape"].get("dip_quantiles"):
        table = model["shape"]["dip_quantiles"]
    hs = sorted(int(k) for k in table)
    best = min(hs, key=lambda x: abs(x - h))
    return table[str(best)]


def earnings_jumps(own_ratios: list[float], model: dict) -> list[float]:
    """Earnings reactions in units of the base daily sigma: the stock's own (most recent 12) when it
    has at least MIN_EARN_EVENTS, else the pooled set."""
    if len(own_ratios) >= MIN_EARN_EVENTS:
        return own_ratios[-12:]
    return model["earnings"]["pooled_ratios"]


def terminal_prices(spot: float, sigma_d: float, h: int, model: dict,
                    jumps: list[float] | None = None, vol_mult: float = 1.0,
                    demean: bool = False, state: str = "none") -> list[float]:
    """Equally weighted prices at expiry. h = trading days to expiry. jumps = earnings reactions in
    sigma units (each re-scaled by today's base sigma), added when the expiry spans a report.
    demean: remove the shape's average drift (a stress case). state: 'dip' or 'none'."""
    z = _shape(model, h, state)
    if demean:
        mu = sum(z) / len(z)
        z = [q - mu for q in z]
    scale = sigma_d * vol_mult * math.sqrt(h)
    base = [scale * q for q in z]
    if not jumps:
        return [spot * math.exp(x) for x in base]
    js = [j * sigma_d * vol_mult for j in jumps]
    return [spot * math.exp(x + j) for x in base for j in js]


def prob_above(samples: list[float], k: float) -> float:
    return sum(1 for s in samples if s > k) / len(samples)


# ------------------------------------------------------------------ plays

def payoff(legs: list[dict], s: float) -> float:
    """Value at expiry per share of a set of legs: {"type": "call"|"put", "strike", "qty" (+ long)}."""
    v = 0.0
    for lg in legs:
        intr = max(0.0, s - lg["strike"]) if lg["type"] == "call" else max(0.0, lg["strike"] - s)
        v += lg["qty"] * intr
    return v


def fill(leg_quote: dict, qty: int) -> float:
    """Price we expect to pay (+) or receive (-) per share for one leg."""
    bid, ask = leg_quote["bid"], leg_quote["ask"]
    mid = (bid + ask) / 2
    half = (ask - bid) / 2
    px = mid + FILL_FRACTION * half if qty > 0 else mid - FILL_FRACTION * half
    return qty * px


def evaluate(legs: list[dict], quotes: list[dict], samples) -> dict:
    """Profit per contract-set (x100) at expiry over the samples, after entry costs, fees and the
    cost of closing any leg that ends in the money. Vectorized over the samples."""
    S = np.asarray(samples, dtype=float)
    entry = sum(fill(q, lg["qty"]) for lg, q in zip(legs, quotes))          # + debit, - credit
    fees = FEE_PER_CONTRACT * sum(abs(lg["qty"]) for lg in legs)
    val = np.zeros_like(S)
    close_cost = np.zeros_like(S)
    for lg, q in zip(legs, quotes):
        k = lg["strike"]
        if lg["type"] == "call":
            val += lg["qty"] * np.maximum(S - k, 0.0)
            itm = S > k
        else:
            val += lg["qty"] * np.maximum(k - S, 0.0)
            itm = S < k
        close_cost += np.where(itm, FILL_FRACTION * (q["ask"] - q["bid"]) / 2, 0.0)
    pnl = 100 * (val - entry - close_cost) - fees
    worst = float(pnl.min())
    return {"entry": round(entry, 4), "ev": float(pnl.mean()), "pop": float(np.mean(pnl > 0)),
            "worst": worst, "best": float(pnl.max()),
            "p_worst": float(np.mean(pnl <= worst * 0.95 + 1e-9)) if worst < 0 else 0.0}


def max_loss(kind: str, legs: list[dict], entry: float) -> float:
    """Capital at risk per contract-set ($): what a broker holds against it."""
    if kind in ("long_call", "long_put", "call_debit", "put_debit"):
        return 100 * entry
    if kind in ("put_credit", "call_credit"):
        width = abs(legs[0]["strike"] - legs[1]["strike"])
        return 100 * (width + entry)                    # entry is negative (credit)
    if kind == "short_put":
        return 100 * (legs[0]["strike"] + entry)        # cash-secured
    raise ValueError(kind)


def liquid(q: dict, selling: bool = False) -> bool:
    bid, ask = q.get("bid") or 0, q.get("ask") or 0
    if ask <= 0 or bid < 0 or ask < bid:
        return False
    mid = (bid + ask) / 2
    if mid <= 0 or (ask - bid) / mid > MAX_SPREAD_PCT:
        return False
    if (q.get("oi") or 0) < MIN_OI:
        return False
    return not selling or bid >= MIN_BID


def market_prob_above(calls: list[dict], k: float, puts: list[dict] | None = None,
                      spot: float | None = None) -> float | None:
    """The market's own (risk-neutral) chance the stock ends above k, read off option prices of the
    same expiry: minus the slope of call mids across the strikes around k, or, below the spot, one
    minus the slope of put mids (out-of-the-money puts are quoted tighter than deep in-the-money
    calls, whose noisy mids read SPY 545 as an 86% chance on 2026-12-07 when the puts said 99%).
    Ours, from the prices; not the broker's 'chance of profit'."""
    def slope(rows):
        pts = sorted((c["strike"], (c["bid"] + c["ask"]) / 2) for c in rows
                     if c.get("ask", 0) > 0 and c.get("bid") is not None)
        lo = [x for x in pts if x[0] <= k]
        hi = [x for x in pts if x[0] > k]
        if not lo or not hi or hi[0][0] <= lo[-1][0]:
            return None
        (k1, v1), (k2, v2) = lo[-1], hi[0]
        return (v2 - v1) / (k2 - k1)

    if puts and spot is not None and k < spot:
        sl = slope(puts)                                # d(put)/dK = chance of ending below K
        if sl is not None:
            return max(0.0, min(1.0, 1 - sl))
    sl = slope(calls)                                   # d(call)/dK = minus the chance above K
    return None if sl is None else max(0.0, min(1.0, -sl))


def structures(calls: dict[float, dict], puts: dict[float, dict], spot: float,
               widths_pct=(0.025, 0.05, 0.10)) -> list[tuple[str, list[dict], list[dict]]]:
    """Every single leg and vertical worth pricing for one expiry. calls/puts: {strike: quote}.
    Strikes between 25% below and 25% above spot. Verticals use the listed strike nearest each
    width. Short calls are only ever the short leg of a spread (no naked calls)."""
    out = []
    ks_c = sorted(k for k in calls if 0.75 * spot <= k <= 1.25 * spot)
    ks_p = sorted(k for k in puts if 0.75 * spot <= k <= 1.25 * spot)

    def nearest(ks, target):
        return min(ks, key=lambda k: abs(k - target)) if ks else None

    for k in ks_c:
        q = calls[k]
        if liquid(q):
            out.append(("long_call", [{"type": "call", "strike": k, "qty": 1}], [q]))
        for w in widths_pct:
            k2 = nearest(ks_c, k + w * spot)
            if k2 is None or k2 <= k:
                continue
            q2 = calls[k2]
            if liquid(q) and liquid(q2, selling=True):
                out.append(("call_debit", [{"type": "call", "strike": k, "qty": 1},
                                           {"type": "call", "strike": k2, "qty": -1}], [q, q2]))
            if liquid(q, selling=True) and liquid(q2) and k >= spot:
                out.append(("call_credit", [{"type": "call", "strike": k, "qty": -1},
                                            {"type": "call", "strike": k2, "qty": 1}], [q, q2]))
    for k in ks_p:
        q = puts[k]
        if liquid(q):
            out.append(("long_put", [{"type": "put", "strike": k, "qty": 1}], [q]))
        if liquid(q, selling=True) and k <= spot:
            out.append(("short_put", [{"type": "put", "strike": k, "qty": -1}], [q]))
        for w in widths_pct:
            k2 = nearest(ks_p, k - w * spot)
            if k2 is None or k2 >= k:
                continue
            q2 = puts[k2]
            if liquid(q) and liquid(q2, selling=True):
                out.append(("put_debit", [{"type": "put", "strike": k, "qty": 1},
                                          {"type": "put", "strike": k2, "qty": -1}], [q, q2]))
            if liquid(q, selling=True) and liquid(q2) and k <= spot:
                out.append(("put_credit", [{"type": "put", "strike": k, "qty": -1},
                                           {"type": "put", "strike": k2, "qty": 1}], [q, q2]))
    return out


def score_expiry(sym: str, expiry: str, dte_cal: int, h: int, spot: float, sigma_d: float,
                 calls: dict, puts: dict, model: dict, jumps: list[float] | None = None,
                 max_risk: float | None = None, min_pop: float = MIN_POP,
                 state: str = "none", max_pop: float = MAX_POP) -> list[dict]:
    """All plays on one expiry that pass: liquid legs, our chance of profit between min_pop and max_pop, expected
    profit after costs > 0 under the base AND every stressed model, and (optionally) a capital at
    risk no larger than max_risk. h = trading days to expiry."""
    if not (MIN_DTE <= dte_cal <= MAX_DTE) or sigma_d <= 0:
        return []
    base = np.sort(np.asarray(terminal_prices(spot, sigma_d, h, model, jumps, state=state)))
    stress = [np.asarray(terminal_prices(spot, sigma_d, h, model, jumps, m, dm, state)) for m, dm in STRESS]
    call_rows = [dict(strike=k, **q) for k, q in calls.items()]
    put_rows = [dict(strike=k, **q) for k, q in puts.items()]
    out = []
    n = len(base)
    for kind, legs, qs in structures(calls, puts, spot):
        # quick screen: chance of finishing beyond the breakeven (exact for these monotone payoffs
        # before the small closing cost); most plays die here, cheaply
        entry = sum(fill(q, lg["qty"]) for lg, q in zip(legs, qs))
        be0 = breakeven(kind, legs, entry)
        if be0 is not None:
            above = 1 - np.searchsorted(base, be0, side="right") / n
            quick = above if kind in ("long_call", "call_debit", "put_credit", "short_put") else 1 - above
            if quick < min_pop - 0.02:
                continue
        e = evaluate(legs, qs, base)
        if e["pop"] < min_pop or e["pop"] > max_pop or e["ev"] <= 0:
            continue
        risk = max_loss(kind, legs, e["entry"])
        if risk <= 0 or (max_risk is not None and risk > max_risk):
            continue
        s_ev = [evaluate(legs, qs, s)["ev"] for s in stress]
        worst_ev = min([e["ev"]] + s_ev)
        if worst_ev <= 0:
            continue
        be = breakeven(kind, legs, e["entry"])
        mkt = None
        if be is not None:
            above = market_prob_above(call_rows, be, put_rows, spot)
            if above is not None:
                mkt = above if kind in ("long_call", "call_debit", "put_credit", "short_put") else 1 - above
        out.append({
            "sym": sym, "expiry": expiry, "dte": dte_cal, "kind": kind,
            "legs": [{"type": lg["type"], "strike": lg["strike"], "qty": lg["qty"],
                      "bid": q["bid"], "ask": q["ask"], "oi": q.get("oi"), "delta": q.get("delta")}
                     for lg, q in zip(legs, qs)],
            "spot": spot, "entry": e["entry"], "risk": round(risk, 2),
            "ev": round(e["ev"], 2), "ev_worst": round(worst_ev, 2),
            "pop": round(e["pop"], 4), "pop_mkt": None if mkt is None else round(mkt, 4),
            "max_gain": round(e["best"], 2), "max_loss": round(e["worst"], 2),
            "p_max_loss": round(e["p_worst"], 4), "breakeven": be,
            "edge": round(worst_ev / risk, 5),
            "edge_30d": round(worst_ev / risk * 30 / max(dte_cal, 1), 5),
            "sigma_ann": round(sigma_d * math.sqrt(TRADING_DAYS), 4),
            "earnings_in_window": bool(jumps),
            "setup": state,
            "strategy": "dip" if state == "dip" else "price",
        })
    return out


def breakeven(kind: str, legs: list[dict], entry: float) -> float | None:
    """Underlying price at expiry where the play breaks even before costs."""
    k = legs[0]["strike"]
    if kind in ("long_call", "call_debit"):
        return k + entry
    if kind in ("long_put", "put_debit"):
        return k - entry
    if kind in ("put_credit", "short_put"):
        return k + entry                     # entry < 0: short strike minus the credit
    if kind == "call_credit":
        return k - entry
    return None


def best_per_symbol(plays: list[dict], top: int = 15, per_symbol: int = 1) -> list[dict]:
    """Highest edge first, at most `per_symbol` plays per underlying so one name cannot fill the
    list, and at most one per (symbol, kind)."""
    plays = sorted(plays, key=lambda p: (-p["edge_30d"], -p["pop"]))
    seen: dict[str, int] = {}
    out = []
    for p in plays:
        if seen.get(p["sym"], 0) >= per_symbol:
            continue
        seen[p["sym"]] = seen.get(p["sym"], 0) + 1
        out.append(p)
        if len(out) >= top:
            break
    return out


def trading_days_between(a: date, b: date, holidays: set[date] | None = None) -> int:
    """Weekdays after a up to and including b, less holidays."""
    n, d = 0, a.toordinal()
    for o in range(d + 1, b.toordinal() + 1):
        x = date.fromordinal(o)
        if x.weekday() < 5 and not (holidays and x in holidays):
            n += 1
    return n
