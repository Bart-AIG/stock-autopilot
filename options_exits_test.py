#!/usr/bin/env python3
"""
options_exits_test.py: does managing a SPY put credit spread the way most income guides teach
(take profit at half the credit, stop at a multiple of the credit, close before the final week,
sell only when implied volatility is high) beat holding it to expiration? Research only: no
routine imports this and nothing here places an order.

Why it exists (Ryan, live turn 2026-12-16): he shared a guide, "How to Trade Options to Make
Consistent Income" (@MikeTheTrader), and asked whether to add its method. Its trade is our tested
trade: a ~27-delta SPY-style put spread, 30-45 days out. Its management rules are the part
docs/options-research-2026-11-13.md section 6.3 listed as untested ("an exit at half the credit
using daily bars"). This tests them on the same 106 monthly cycles.

DATA
  Entry prices: data/options/spy_put_cycles.json (real closes, as in options_backtest.py).
  Daily marks between entry and expiration are MODELLED, because the pull kept entry prices only:
  each leg is re-priced every close with Black-Scholes at SPY's close and its own entry implied
  volatility scaled by VIX(t) / VIX(entry). At entry the model equals the real price; at
  expiration the result is the real intrinsic value. Only the path in between is modelled.
  SPY and VIX closes: data/bottom/SPY.csv (unadjusted, FMP), data/bottom/VIX.csv (Cboe).

RULES (checked at each daily close; a fill is the modelled close plus costs)
  take profit   the spread's mark is at or below (1 - tp) x the entry credit
  stop          the spread's mark is at or above (1 + stop) x the entry credit (loss = stop x credit)
  time          close at the first close with dte_exit or fewer days left
  IV filter     enter only when the VIX's 252-day rank at entry is at least ivr
  No re-entry inside a cycle: after an early exit the money waits for the next monthly entry.

USAGE
  python3 options_exits_test.py            the table, at the modelled cost
  python3 options_exits_test.py --cost 2   the same at twice the cost
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from options_backtest import Costs, bs_put, growth, iv_put, load, years

HERE = Path(__file__).resolve().parent
W = 5            # spread width, dollars
Z = 0.5          # short strike: z = 0.5, about 27 delta (the guide's 95 put on a $100 stock)


def closes() -> pd.DataFrame:
    spy = pd.read_csv(HERE / "data" / "bottom" / "SPY.csv", usecols=["date", "close"]).rename(columns={"close": "spy"})
    vix = pd.read_csv(HERE / "data" / "bottom" / "VIX.csv", usecols=["date", "close"]).rename(columns={"close": "vix"})
    d = spy.merge(vix, on="date").set_index("date").sort_index()
    lo, hi = d.vix.rolling(252).min(), d.vix.rolling(252).max()
    d["ivr"] = (d.vix - lo) / (hi - lo)
    return d


def paths(df: pd.DataFrame, px: pd.DataFrame) -> list[dict]:
    """Per cycle: entry facts plus the modelled spread mark at every close up to expiration."""
    out = []
    for c in df.itertuples():
        S0, T0 = c.S0, c.dte / 365
        Ks, Ps = df.at[c.Index, f"K{Z}"], df.at[c.Index, f"P{Z}"]
        Kl, Pl = Ks - W, df.at[c.Index, f"Pw{Z}_{W}"]
        iv_s, iv_l = iv_put(S0, Ks, T0, Ps), iv_put(S0, Kl, T0, Pl)
        seg = px.loc[(px.index > c.entry) & (px.index < c.exp)]
        exp = pd.Timestamp(c.exp)
        marks = []
        for d, row in seg.iterrows():
            T = (exp - pd.Timestamp(d)).days / 365
            k = row.vix / c.vix
            ms, ml = bs_put(row.spy, Ks, T, iv_s * k), bs_put(row.spy, Kl, T, iv_l * k)
            marks.append(((exp - pd.Timestamp(d)).days, ms, ml))
        out.append({"entry": c.entry, "exp": c.exp, "ST": c.ST, "Ks": Ks, "Kl": Kl, "Ps": Ps, "Pl": Pl,
                    "ivr": float(px.ivr.get(c.entry, np.nan)), "marks": marks})
    return out


def run(cyc: list[dict], cost: Costs, tp=None, stop=None, dte_exit=None, ivr=None, ivr_below=None) -> pd.DataFrame:
    rows = []
    for c in cyc:
        if ivr is not None and not (c["ivr"] >= ivr):
            continue
        if ivr_below is not None and not (c["ivr"] < ivr_below):
            continue
        credit = c["Ps"] - c["Pl"] - cost.half(c["Ps"]) - cost.half(c["Pl"]) - 2 * cost.fee
        gross = c["Ps"] - c["Pl"]
        risk = W - credit
        pnl, why = None, "expiry"
        for dte, ms, ml in c["marks"]:
            mark = ms - ml
            hit = ((tp is not None and mark <= (1 - tp) * gross) and "profit") or \
                  ((stop is not None and mark >= (1 + stop) * gross) and "stop") or \
                  ((dte_exit is not None and dte <= dte_exit) and "time")
            if hit:
                debit = mark + cost.half(max(ms, 0.01)) + cost.half(max(ml, 0.01)) + 2 * cost.fee
                pnl, why = credit - debit, hit
                break
        if pnl is None:
            ST = c["ST"]
            loss = max(c["Ks"] - ST, 0) - max(c["Kl"] - ST, 0)
            near = ST < c["Ks"] * 1.01
            exit_cost = (cost.half(max(max(c["Ks"] - ST, 0), 0.05)) + cost.half(max(max(c["Kl"] - ST, 0), 0.05))
                         + 2 * cost.fee) if near else 0.0
            pnl = credit - loss - exit_cost
        rows.append({"entry": c["entry"], "exp": c["exp"], "credit": credit, "risk": risk, "pnl": pnl, "why": why})
    return pd.DataFrame(rows)


def summary(label: str, r: pd.DataFrame, yrs: float) -> dict:
    R = (r.pnl / r.risk).values
    n = len(R)
    out = {"rules": label, "trades": n, "win %": round(100 * (r.pnl > 0).mean(), 1),
           "avg P/L $": round(100 * r.pnl.mean(), 1), "avg win $": round(100 * r.pnl[r.pnl > 0].mean()),
           "avg loss $": round(100 * r.pnl[r.pnl < 0].mean()) if (r.pnl < 0).any() else 0,
           "worst $": round(100 * r.pnl.min()), "total $": round(100 * r.pnl.sum()),
           "t": round(R.mean() / (R.std(ddof=1) / math.sqrt(n)), 2),
           "exits p/s/t/x": "/".join(str(int((r.why == w).sum())) for w in ("profit", "stop", "time", "expiry"))}
    for f in (0.02, 0.05, 0.20):
        g, dd = growth(R, f, yrs)
        out[f"{int(f * 100)}% at risk"] = f"{g:.1f}% / {dd:.0f}%"
    return out


VARIANTS = [
    ("hold to expiration (the 2026-11-13 test)", {}),
    ("take profit at 50%", {"tp": 0.5}),
    ("stop at 2x credit", {"stop": 2.0}),
    ("50% profit + 2x stop", {"tp": 0.5, "stop": 2.0}),
    ("50% profit + 2x stop + close at 7 days", {"tp": 0.5, "stop": 2.0, "dte_exit": 7}),
    ("50% profit + 2x stop + close at 14 days", {"tp": 0.5, "stop": 2.0, "dte_exit": 14}),
    ("50% profit + close at 7 days (no stop)", {"tp": 0.5, "dte_exit": 7}),
    ("guide's full set, VIX rank >= 30%", {"tp": 0.5, "stop": 2.0, "dte_exit": 7, "ivr": 0.30}),
    ("guide's full set, VIX rank >= 50%", {"tp": 0.5, "stop": 2.0, "dte_exit": 7, "ivr": 0.50}),
    ("hold to expiration, VIX rank >= 30%", {"ivr": 0.30}),
    ("hold to expiration, VIX rank < 30%", {"ivr_below": 0.30}),
]


def main(argv: list[str]) -> int:
    mult = float(argv[argv.index("--cost") + 1]) if "--cost" in argv else 1.0
    cost = Costs(mult)
    df = load()
    px = closes()
    cyc = paths(df, px)
    yrs = years(df)
    rows = []
    for label, kw in VARIANTS:
        rows.append(summary(label, run(cyc, cost, **kw), yrs))
    pd.set_option("display.width", 250, "display.max_columns", 30)
    print(f"{len(cyc)} cycles, {cyc[0]['entry']} to {cyc[-1]['exp']}, {yrs:.2f} years, cost x{mult}. "
          f"$5-wide SPY put spread, short z={Z}. Growth columns: CAGR / max drawdown at that share of capital at risk each month.")
    print(pd.DataFrame(rows).to_string(index=False))
    base = run(cyc, cost)
    print(f"\ncheck: hold-to-expiration average ${100 * base.pnl.mean():.2f} a spread "
          f"(options_backtest.py reports $15.0 at cost x1)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
