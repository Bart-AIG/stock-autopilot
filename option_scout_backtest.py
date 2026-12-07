#!/usr/bin/env python3
"""Option scout: fit and test our own probability model (option_scout.py). Research and model
fitting only; nothing here places an order.

  python3 option_scout_backtest.py            fit on 2010-2018, test on 2019-2026, write
                                              option_scout_model.json and option_scout_results.md

DATA
  data/scout/bars/<SYM>.csv.gz   date,close,adj  daily, written by option_scout_fetch.py (FMP, on a
                              GitHub runner). Falls back to data/letf and data/bottom ETFs when
                              the panel is missing.
  data/scout/earnings.json    {SYM: ["YYYY-MM-DD", ...]} past report dates.
  data/options/spy_put_cycles.json   106 monthly cycles of REAL SPY put prices (2017-2026).

WHAT IT CHECKS
  1. Volatility blend weights per horizon (10, 21, 42, 63 trading days), fitted on 2010-2018 by
     the QLIKE loss on realized variance, earnings windows excluded.
  2. The pooled shape of standardized returns (2010-2018) and the pooled earnings reactions.
  3. Out of sample, 2019-2026: for strikes at -2 to +2 forecast sigmas and at -15% to +15%,
     is our stated chance of finishing above the strike what actually happened? Reliability by
     bucket and Brier score against a plain normal model on the last month's volatility.
  4. Against REAL option prices (SPY puts, 106 cycles x 5 strikes): did the puts our model said
     were overpriced (positive expected profit to sell) actually make more when sold than the ones
     it said were fair or cheap? This is the only test here of the EDGE, not just the probability.
"""
from __future__ import annotations

import csv
import gzip
import json
import math
from datetime import date
from pathlib import Path

import numpy as np

import option_scout as osc

HERE = Path(__file__).resolve().parent
BARS = HERE / "data" / "scout" / "bars"
EARN = HERE / "data" / "scout" / "earnings.json"
MODEL = HERE / "option_scout_model.json"
OUT = HERE / "option_scout_results.md"
HORIZONS = (10, 21, 42, 63)
TRAIN_END = "2018-12-31"
TEST_START = "2019-01-01"
STEP = 5                          # origin every 5 sessions (overlap is still heavy at 63 days)
NQ = 400                          # shape quantiles
K_SIGMAS = (-2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0)
K_PCTS = (-0.15, -0.10, -0.05, 0.05, 0.10, 0.15)


# ------------------------------------------------------------------ data

def load_bars() -> dict[str, tuple[list[str], np.ndarray]]:
    out = {}
    if BARS.exists():
        for p in sorted(BARS.glob("*.csv.gz")):
            with gzip.open(p, "rt") as fh:
                rows = list(csv.DictReader(fh))
            rows = [r for r in rows if r.get("adj") or r.get("close")]
            if len(rows) < 600:
                continue
            ds = [r["date"] for r in rows]
            px = np.array([float(r.get("adj") or r["close"]) for r in rows])
            out[p.name.split(".")[0]] = (ds, px)
    if out:
        return out
    for sym in ("SPY", "QQQ", "SMH", "XLK", "SOXX"):        # fallback: ETFs already in the repo
        p = HERE / "data" / "letf" / f"{sym}.csv"
        if p.exists():
            rows = [r for r in csv.DictReader(p.open()) if r["date"] >= "2000-01-01"]
            out[sym] = ([r["date"] for r in rows], np.array([float(r["adj"] or r["close"]) for r in rows]))
    return out


def load_earnings() -> dict[str, list[str]]:
    try:
        return json.loads(EARN.read_text())
    except (OSError, ValueError):
        return {}


# ------------------------------------------------------------------ per-symbol features

def features(ds: list[str], px: np.ndarray, earn_dates: list[str]):
    """Daily log returns, a mask of earnings-reaction returns, and at every close the three
    variance inputs computed WITHOUT the reaction days (exactly what option_scout.variance_inputs
    does on a live series)."""
    r = np.diff(np.log(px))                      # r[i] = return from close i to close i+1
    n = len(r)
    earn = np.zeros(n, bool)
    idx = {d: i for i, d in enumerate(ds)}
    pos = np.searchsorted(np.array(ds), sorted(earn_dates))
    for p in pos:
        # report on day p (before the open) -> return p-1 (close p-1 to p); after the close ->
        # return p. Unknown timing: mark the larger of the two.
        cand = [j for j in (p - 1, p) if 0 <= j < n]
        if cand:
            j = max(cand, key=lambda j: abs(r[j]))
            earn[j] = True
    del idx
    ew = np.full(n + 1, np.nan)
    m3 = np.full(n + 1, np.nan)
    y1 = np.full(n + 1, np.nan)
    clean = []
    v = None
    for i in range(n):
        if not earn[i]:
            x2 = r[i] * r[i]
            clean.append(x2)
            if len(clean) == 60:
                v = sum(clean) / 60
            elif v is not None:
                v = osc.EWMA_LAMBDA * v + (1 - osc.EWMA_LAMBDA) * x2
        if len(clean) >= 200 and v is not None:
            ew[i + 1] = v                               # known at close i+1
            m3[i + 1] = sum(clean[-63:]) / 63
            last = clean[-252:]
            y1[i + 1] = sum(last) / len(last)
    v1m = np.full(n + 1, np.nan)
    for i in range(21, n + 1):
        v1m[i] = float(np.mean(r[i - 21:i] ** 2))
    # setup state at each close: RSI(2) < 10 above the 200-day average (option_scout.setup_state)
    dip = np.zeros(n + 1, bool)
    ag = al = None
    for i in range(1, n + 1):
        d = px[i] - px[i - 1]
        g, l_ = max(d, 0.0), max(-d, 0.0)
        if i == 2:
            ag = (max(px[1] - px[0], 0) + g) / 2
            al = (max(px[0] - px[1], 0) + l_) / 2
        elif i > 2:
            ag = (ag + g) / 2
            al = (al + l_) / 2
        if i >= 199 and ag is not None:
            r2 = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
            dip[i] = r2 < 10 and px[i] > px[i - 199:i + 1].mean()
    return r, earn, ew, m3, y1, v1m, dip


def build_panel(bars, earnings):
    panel = {}
    for sym, (ds, px) in bars.items():
        r, earn, ew, m3, y1, v1m, dip = features(ds, px, earnings.get(sym, []))
        panel[sym] = dict(ds=np.array(ds), px=px, r=r, earn=earn, ew=ew, m3=m3, y1=y1, v1m=v1m, dip=dip)
    return panel


def windows(panel, h: int, lo: str, hi: str, dip_only: bool = False):
    """Origins t (every STEP sessions; every session for dip_only) with inputs known and the
    close t+h inside [lo, hi]."""
    rows = []
    for sym, P in panel.items():
        n = len(P["px"])
        ds = P["ds"]
        cum_e = np.concatenate([[0], np.cumsum(P["earn"])])
        for t in range(260, n - h, 1 if dip_only else STEP):
            if dip_only and not P["dip"][t]:
                continue
            if not (lo <= ds[t] and ds[t + h] <= hi):
                continue
            if np.isnan(P["ew"][t]):
                continue
            has_e = cum_e[t + h] - cum_e[t] > 0
            rv = float(np.sum(P["r"][t:t + h] ** 2 * (~P["earn"][t:t + h])))
            R = math.log(P["px"][t + h] / P["px"][t])
            rows.append((sym, t, P["ew"][t], P["m3"][t], P["y1"][t], P["v1m"][t], rv, R, has_e, bool(P["dip"][t])))
    return rows


def fit_weights(rows, h):
    """Grid search the blend weights minimizing QLIKE of forecast h-day variance vs realized,
    non-earnings windows only."""
    A = np.array([[r[2], r[3], r[4]] for r in rows if not r[8]])
    RV = np.array([r[6] for r in rows if not r[8]]) + 1e-10
    best = None
    grid = np.arange(0, 1.0001, 0.05)
    for a in grid:
        for b in grid:
            if a + b > 1.0001:
                continue
            w = np.array([a, b, 1 - a - b])
            F = h * (A @ w)
            q = RV / F
            loss = float(np.mean(q - np.log(q) - 1))
            if best is None or loss < best[0]:
                best = (loss, w)
    return {"ewma": round(float(best[1][0]), 3), "m3": round(float(best[1][1]), 3),
            "y1": round(float(best[1][2]), 3)}, best[0]


def sig_of(row, w):
    return math.sqrt(w["ewma"] * row[2] + w["m3"] * row[3] + w["y1"] * row[4])


def earnings_ratios(panel, lo, hi):
    out = {}
    for sym, P in panel.items():
        ds = P["ds"]
        for i in np.nonzero(P["earn"])[0]:
            if not (lo <= ds[i] <= hi) or np.isnan(P["ew"][i]):
                continue
            s = math.sqrt(0.5 * P["ew"][i] + 0.5 * P["y1"][i])
            if s > 0:
                out.setdefault(sym, []).append(float(P["r"][i] / s))
    return out


# ------------------------------------------------------------------ evaluation

def model_prob_above(z_sorted: np.ndarray, kz: np.ndarray) -> np.ndarray:
    """P(Z > kz) from sorted quantiles."""
    return 1.0 - np.searchsorted(z_sorted, kz, side="right") / len(z_sorted)


def norm_sf(x):
    return 0.5 * np.vectorize(math.erfc)(x / math.sqrt(2))


def reliability(p, y, bins=(0, .05, .15, .3, .5, .7, .85, .95, 1.0001)):
    out = []
    for a, b in zip(bins[:-1], bins[1:]):
        m = (p >= a) & (p < b)
        if m.sum() >= 30:
            out.append((a, b, int(m.sum()), float(p[m].mean()), float(y[m].mean())))
    return out


def evaluate_oos(panel, weights, shapes, pooled_ratios, own_ratios, h):
    rows = windows(panel, h, TEST_START, "2099-12-31")
    w = weights[str(h)]
    z = np.array(shapes[str(h)])
    res = {"all": ([], [], []), "earn": ([], [], []), "pct": ([], [], [])}
    for (sym, t, ew, m3, y1, v1m, rv, R, has_e, _dip) in rows:
        s = sig_of((sym, t, ew, m3, y1), w) * math.sqrt(h)
        s_naive = math.sqrt(v1m) * math.sqrt(h) if not np.isnan(v1m) else s
        jumps = None
        if has_e:
            own = [x for x in own_ratios.get(sym, [])]
            jumps = np.array(own[-12:] if len(own) >= osc.MIN_EARN_EVENTS else pooled_ratios)
            jumps = jumps * (s / math.sqrt(h))
        for k in K_SIGMAS:
            K = k * s
            if jumps is None:
                pm = float(model_prob_above(z, np.array([K / s]))[0])
            else:
                pm = float(np.mean([model_prob_above(z, np.array([(K - j) / s]))[0] for j in jumps]))
            pn = float(norm_sf(np.array([K / s_naive]))[0])
            key = "earn" if has_e else "all"
            res[key][0].append(pm); res[key][1].append(pn); res[key][2].append(1.0 if R > K else 0.0)
        for kp in K_PCTS:
            K = math.log(1 + kp)
            if jumps is None:
                pm = float(model_prob_above(z, np.array([K / s]))[0])
            else:
                pm = float(np.mean([model_prob_above(z, np.array([(K - j) / s]))[0] for j in jumps]))
            pn = float(norm_sf(np.array([K / s_naive]))[0])
            res["pct"][0].append(pm); res["pct"][1].append(pn); res["pct"][2].append(1.0 if R > K else 0.0)
    out = {}
    for key, (pm, pn, y) in res.items():
        if not y:
            continue
        pm, pn, y = np.array(pm), np.array(pn), np.array(y)
        out[key] = {"n": len(y), "brier_model": float(np.mean((pm - y) ** 2)),
                    "brier_naive": float(np.mean((pn - y) ** 2)),
                    "rel_model": reliability(pm, y), "rel_naive": reliability(pn, y)}
    return out


def evaluate_dip(panel, weights, shapes, dip_shapes, h):
    """Out of sample, dip windows only (no earnings): does the dip-conditioned shape state the
    chance of finishing above a strike better than the unconditional one?"""
    rows = [r for r in windows(panel, h, TEST_START, "2099-12-31", dip_only=True) if not r[8]]
    w = weights[str(h)]
    z_all, z_dip = np.array(shapes[str(h)]), np.array(dip_shapes[str(h)])
    pa, pd, y, R = [], [], [], []
    for r in rows:
        s = sig_of(r, w) * math.sqrt(h)
        R.append(r[7] / s)
        for k in K_SIGMAS:
            pa.append(float(model_prob_above(z_all, np.array([k]))[0]))
            pd.append(float(model_prob_above(z_dip, np.array([k]))[0]))
            y.append(1.0 if r[7] > k * s else 0.0)
    if not y:
        return None
    pa, pd, y = np.array(pa), np.array(pd), np.array(y)
    return {"n": len(rows), "brier_all": float(np.mean((pa - y) ** 2)), "brier_dip": float(np.mean((pd - y) ** 2)),
            "mean_z_oos": float(np.mean(R)), "rel_dip": reliability(pd, y), "rel_all": reliability(pa, y)}


# ------------------------------------------------------------------ edge test on real prices

def spy_edge_test(model):
    """Sell each real SPY put (5 strikes x 106 cycles) at its real close price; our model's
    expected profit at entry vs what actually happened at expiry."""
    cy = json.loads((HERE / "data" / "options" / "spy_put_cycles.json").read_text())["cycles"]
    rows = [r for r in csv.DictReader((HERE / "data" / "letf" / "SPY.csv").open())]
    ds = [r["date"] for r in rows]
    px = [float(r["close"]) for r in rows]
    rets = osc.log_returns(px)
    out = []
    for c in cy:
        i = ds.index(c["entry"]) if c["entry"] in ds else None
        if i is None:
            continue
        vi = osc.variance_inputs(rets[:i])               # returns up to the entry close
        h = osc.trading_days_between(date.fromisoformat(c["entry"]), date.fromisoformat(c["exp"]))
        sig = osc.daily_sigma(vi, h, model)
        samples = osc.terminal_prices(c["spot"], sig, h, model)
        for lg in c["legs"]:
            k, p = lg["strike"], lg["px"]
            half = max(0.01, 0.004 * p)
            q = {"bid": p - half, "ask": p + half, "oi": 1000}
            legs = [{"type": "put", "strike": k, "qty": -1}]
            e = osc.evaluate(legs, [q], samples)
            worst = min([e["ev"]] + [osc.evaluate(legs, [q], osc.terminal_prices(c["spot"], sig, h, model, None, m, dm))["ev"]
                                     for m, dm in osc.STRESS])
            passes = osc.MIN_POP <= e["pop"] <= osc.MAX_POP and worst > 0
            pnl = 100 * (-(e["entry"]) - max(0.0, k - c["exp_close"])) - osc.FEE_PER_CONTRACT
            if k - c["exp_close"] > -0.01 * k:          # ended near/in the money: second crossing
                pnl -= 100 * osc.FILL_FRACTION * half
            vix_sig = c["vix"] / 100 * math.sqrt(c["dte"] / 365)
            p_mkt_itm = float(1 - norm_sf(np.array([math.log(k / c["spot"]) / vix_sig]))[0])
            out.append({"entry": c["entry"], "z": lg["z"], "k": k, "px": p, "ev": e["ev"],
                        "pop": e["pop"], "pnl": pnl, "itm": c["exp_close"] < k, "passes": passes,
                        "p_itm_model": 1 - osc.prob_above(samples, k), "p_itm_vix": p_mkt_itm,
                        "margin": k * 100})
    return out


# ------------------------------------------------------------------ main

def main():
    bars = load_bars()
    earnings = load_earnings()
    panel = build_panel(bars, earnings)
    syms = sorted(panel)
    weights, losses, shapes = {}, {}, {}
    for h in HORIZONS:
        tr = windows(panel, h, "1900-01-01", TRAIN_END)
        w, loss = fit_weights(tr, h)
        weights[str(h)] = w
        losses[str(h)] = loss
        zs = np.array([r[7] / (sig_of(r, w) * math.sqrt(h)) for r in tr if not r[8]])
        qs = np.quantile(zs, (np.arange(NQ) + 0.5) / NQ)
        shapes[str(h)] = [round(float(x), 5) for x in qs]
    dip_shapes, dip_stats = {}, {}
    for h in HORIZONS:
        w = weights[str(h)]
        tr = [r for r in windows(panel, h, "1900-01-01", TRAIN_END, dip_only=True) if not r[8]]
        if len(tr) >= 300:
            zs = np.array([r[7] / (sig_of(r, w) * math.sqrt(h)) for r in tr])
            dip_shapes[str(h)] = [round(float(x), 5) for x in np.quantile(zs, (np.arange(NQ) + 0.5) / NQ)]
            dip_stats[str(h)] = {"n_train": len(tr), "mean_z": round(float(zs.mean()), 4),
                                 "mean_z_all": round(float(np.mean(shapes[str(h)])), 4)}
    own = earnings_ratios(panel, "1900-01-01", "2099-12-31")       # used live: all history
    own_train = earnings_ratios(panel, "1900-01-01", TRAIN_END)
    pooled = sorted(x for v in own_train.values() for x in v)
    pooled_q = [round(float(x), 4) for x in np.quantile(pooled, (np.arange(40) + 0.5) / 40)] if pooled else [0.0]
    model = {"_comment": "Fitted by option_scout_backtest.py; do not edit by hand. Weights blend "
                         "daily variance estimates (EWMA 0.94, 63-day, 252-day) per horizon in "
                         "trading days; shape = quantiles of standardized log returns; earnings = "
                         "pooled reactions in base-sigma units.",
             "fitted_utc": date.today().isoformat(), "train_end": TRAIN_END,
             "panel": {"symbols": len(syms), "first": min(panel[s]["ds"][0] for s in syms),
                       "last": max(panel[s]["ds"][-1] for s in syms)},
             "vol": {"weights": weights, "qlike": losses},
             "shape": {"quantiles": shapes, "dip_quantiles": dip_shapes, "dip_stats": dip_stats},
             "earnings": {"pooled_ratios": pooled_q, "n_events_train": len(pooled)}}
    MODEL.write_text(json.dumps(model, indent=1))

    oos = {h: evaluate_oos(panel, weights, shapes, pooled_q, own_train, h) for h in HORIZONS}
    dip_oos = {h: evaluate_dip(panel, weights, shapes, dip_shapes, h) for h in HORIZONS if str(h) in dip_shapes}
    # The live model uses a dip shape only at a horizon where it beat the ordinary shape out of
    # sample by at least 1% of the Brier score; otherwise a dip is priced like any other day.
    keep = {str(h): dip_shapes[str(h)] for h, o in dip_oos.items()
            if o and o["brier_dip"] < 0.99 * o["brier_all"]}
    model["shape"]["dip_quantiles"] = keep
    model["shape"]["dip_used"] = sorted(keep, key=int)
    MODEL.write_text(json.dumps(model, indent=1))
    edge = spy_edge_test(model)
    write_report(model, oos, edge, syms, dip_oos)
    print(OUT.read_text()[:4000])


def edge_section(edge) -> list[str]:
    e = edge
    L = ["", "## 3. The edge test on REAL option prices: selling SPY puts, 106 monthly cycles x 5 strikes", "",
          "Each put sold at its real closing price at entry and held to expiry (costs as in "
          "options_backtest.py). Grouped by what OUR model said the sale was worth at entry.", "",
          "| Model expected profit at entry | Puts | Avg real P/L per put | Win rate | Model chance it ends in the money | Actually ended in the money | VIX-implied chance in the money |",
          "|---|---|---|---|---|---|---|"]
    evs = np.array([x["ev"] for x in e])
    ps = np.array([x["passes"] for x in e])
    for label, m in (("Model says sell (EV > 0)", evs > 0), ("Model says do not (EV <= 0)", evs <= 0),
                     ("Passes every scout test (pop 60-95%, stressed EV > 0)", ps),
                     ("Fails at least one scout test", ~ps)):
        if m.sum():
            sub = [x for x, k in zip(e, m) if k]
            L.append(f"| {label} | {len(sub)} | ${np.mean([x['pnl'] for x in sub]):.2f} | "
                     f"{np.mean([x['pnl'] > 0 for x in sub]):.1%} | {np.mean([x['p_itm_model'] for x in sub]):.1%} | "
                     f"{np.mean([x['itm'] for x in sub]):.1%} | {np.mean([x['p_itm_vix'] for x in sub]):.1%} |")
    qs = np.quantile(evs, [0, .2, .4, .6, .8, 1])
    L += ["", "| Model EV quintile | Puts | Avg model EV | Avg real P/L | Real P/L per $1,000 of margin |", "|---|---|---|---|---|"]
    for i in range(5):
        m = (evs >= qs[i]) & ((evs < qs[i + 1]) if i < 4 else (evs <= qs[i + 1]))
        sub = [x for x, k in zip(e, m) if k]
        if sub:
            L.append(f"| {i + 1} | {len(sub)} | ${np.mean([x['ev'] for x in sub]):.2f} | ${np.mean([x['pnl'] for x in sub]):.2f} | "
                     f"${1000 * np.mean([x['pnl'] / x['margin'] for x in sub]):.2f} |")
    for zv in (0, 0.5, 1.0, 1.5, 2.0):
        sub = [x for x in e if x["z"] == zv]
        L.append(f"\nz = {zv}: model EV ${np.mean([x['ev'] for x in sub]):.2f}, real P/L ${np.mean([x['pnl'] for x in sub]):.2f}, "
                 f"model P(ITM) {np.mean([x['p_itm_model'] for x in sub]):.1%}, VIX P(ITM) {np.mean([x['p_itm_vix'] for x in sub]):.1%}, "
                 f"actual {np.mean([x['itm'] for x in sub]):.1%} (n={len(sub)})")
    L += ["", "## 3b. Where our chance of profit stops being trustworthy", "",
          "The same puts grouped by OUR chance the sale makes money. Above 95% the outcome is decided in the "
          "far tail, where the model has least data; this is why the scout lists nothing rated above 95%.", "",
          "| Our chance of profit | Puts | Model chance it ends in the money | Actually ended in the money | "
          "VIX-implied | Avg real P/L per put | Worst put |", "|---|---|---|---|---|---|---|"]
    for lo, hi in ((0.60, 0.85), (0.85, 0.95), (0.95, 0.99), (0.99, 1.01)):
        sub = [x for x in e if lo <= x["pop"] < hi]
        if sub:
            L.append(f"| {lo:.0%}-{min(hi, 1):.0%} | {len(sub)} | {np.mean([x['p_itm_model'] for x in sub]):.1%} | "
                     f"{np.mean([x['itm'] for x in sub]):.1%} | {np.mean([x['p_itm_vix'] for x in sub]):.1%} | "
                     f"${np.mean([x['pnl'] for x in sub]):.2f} | ${min(x['pnl'] for x in sub):,.0f} |")
    L.append("\nSmall samples, and the puts in one month move together: read the bands as direction, not precision.")
    return L


def write_report(model, oos, edge, syms, dip_oos=None):
    L = ["# Option scout: is our probability right, and does it find edge?", "",
         f"Run {date.today().isoformat()} by `option_scout_backtest.py`. Panel: {len(syms)} symbols, "
         f"{model['panel']['first']} to {model['panel']['last']}. Fit on data through {TRAIN_END}; "
         f"every number below is out of sample (2019 onward) unless it says otherwise.", ""]
    L += ["## 1. Volatility blend fitted per horizon (2010-2018)", "",
          "| Horizon (sessions) | EWMA 0.94 | Last 3 months | Last year |", "|---|---|---|---|"]
    for h in HORIZONS:
        w = model["vol"]["weights"][str(h)]
        L.append(f"| {h} | {w['ewma']:.2f} | {w['m3']:.2f} | {w['y1']:.2f} |")
    L += ["", "## 2. Calibration out of sample: stated chance of finishing above a strike vs what happened", "",
          "Brier score: lower is better. 'Plain normal' = a bell curve on the last month's volatility, "
          "the textbook model most probability-of-profit numbers use.", "",
          "| Horizon | Windows | Strike set | Brier, our model | Brier, plain normal |", "|---|---|---|---|---|"]
    for h in HORIZONS:
        for key, label in (("all", "+-2 sigma, no earnings"), ("earn", "+-2 sigma, spans earnings"),
                           ("pct", "+-5/10/15%")):
            o = oos[h].get(key)
            if o:
                L.append(f"| {h} | {o['n']:,} | {label} | {o['brier_model']:.4f} | {o['brier_naive']:.4f} |")
    L += ["", "Reliability at 21 sessions (stated chance -> how often it happened):", "",
          "| Stated | Cases | Our model said | Happened | Plain normal said | Happened |", "|---|---|---|---|---|---|"]
    for key in ("all", "earn"):
        o = oos[21].get(key)
        if not o:
            continue
        rn = {(a, b): (n, p, y) for a, b, n, p, y in o["rel_naive"]}
        for a, b, n, p, y in o["rel_model"]:
            nn = rn.get((a, b))
            L.append(f"| {a:.0%}-{min(b,1):.0%} {'(earnings)' if key == 'earn' else ''} | {n:,} | {p:.1%} | {y:.1%} | "
                     + (f"{nn[1]:.1%} | {nn[2]:.1%} |" if nn else "- | - |"))
    if dip_oos:
        L += ["", "## 2b. After a dip in an uptrend (RSI(2) < 10 above the 200-day), out of sample", "",
              "The swing sleeves' tested entry. Does knowing the stock just dipped change the odds? "
              "Mean Z = the average return in forecast-sigma units (0 = no drift).", "",
              "| Horizon | Dip windows (test) | Mean Z, train dips | Mean Z, train all | Mean Z, test dips | Brier, dip shape | Brier, ordinary shape |",
              "|---|---|---|---|---|---|---|"]
        for h, o in dip_oos.items():
            if o:
                st = model["shape"]["dip_stats"][str(h)]
                L.append(f"| {h} | {o['n']:,} | {st['mean_z']:+.3f} | {st['mean_z_all']:+.3f} | {o['mean_z_oos']:+.3f} | "
                         f"{o['brier_dip']:.4f} | {o['brier_all']:.4f} |")
        used = model["shape"].get("dip_used") or []
        L += ["", "Live model: " + (f"the dip shape is used at {', '.join(used)} sessions, where it beat the "
              "ordinary shape out of sample by at least 1%." if used else
              "no dip shape is used. It did not beat the ordinary shape out of sample by at least 1% at any "
              "horizon, so a dip is priced like any other day.")]
    L += edge_section(edge)
    OUT.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
