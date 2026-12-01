"""Has betting against "priced to perfection" names paid, and at which price level?
(Ryan, live turn 2026-12-01: find names priced to perfection or beyond, and the levels to be
short or own puts.)

Universe: S&P 100 + Nasdaq-100 constituents as of end-2018 (backtest.py), 159 names. For
2019-2026 that list holds no hindsight. For 2012-2018 it does: those are names that made the
indexes by 2018, i.e. winners, which biases the early years AGAINST a short. The years are
reported separately for that reason.

POINT IN TIME, at each month-end from 2012: the three checks of perfection.checks() that have
history, computed by the production code:
  history  valuation.value() on annual statements filed by that month-end, market value from
           FMP's daily market-cap history (no split / share-count mismatch)
  implied  reverse DCF on P/FCF vs the trailing 5-year revenue CAGR (no forecast history, so
           the live check's "next year's consensus growth" is left out; the backtest is a
           little stricter than the live check)
  runup    12-month return and distance above the 200-day, from adjusted closes
The forward and street checks need analyst forecasts and targets, which have no history here,
so they are not tested. A month-end grade holds for the next month (no look-ahead).

Two tests:
  1. PANEL: every name every month-end. Forward return vs SPY over 21 / 63 / 126 sessions, by
     label and trend state. Does the label predict underperformance at all?
  2. TRIGGERS: day by day, the first close below the 50-day average (after >= 15 of 20 closes
     above it), and a close below the prior 20 sessions' lowest close, both while still above
     the 200-day, 21-session cool-down. Forward return vs SPY, the worst move against a short,
     and a PUT PROXY: a 63-session put priced by Black-Scholes on the prior 63 sessions'
     realized volatility x 1.15, 2% rate, 5% of premium lost to the spread, held to expiry.
     Real implied volatility on these names is usually above realized, so the proxy flatters
     the put.
Each signal month counts once in the t-statistics (signals are averaged within a month).

Network: FMP (FMP_API_KEY). Writes perfection_results.md and data/perfection/{panel,events}.csv.
"""
from __future__ import annotations

import csv
import json
import math
import os
import statistics
import sys
import time
from collections import defaultdict
from datetime import date
from pathlib import Path

import perfection as pf
import valuation
from backtest import NDX100_2018, SP100_2018

HERE = Path(__file__).resolve().parent
OUT = HERE / "perfection_results.md"
DATA = HERE / "data" / "perfection"
FIRST_SIGNAL = "2012-01-01"
HORIZONS = (21, 63, 126)
PUT_DAYS, IV_MULT, RATE, SPREAD = 63, 1.15, 0.02, 0.05
COOLDOWN = 21
PERIODS = (("2012-2018", "2012-01-01", "2018-12-31"), ("2019-2026", "2019-01-01", "2026-12-31"),
           ("all", "2012-01-01", "2026-12-31"))


def g(path, key):
    for i in range(3):
        d = valuation._get(path, key)
        if d is not None:
            return d
        time.sleep(1 + 2 * i)
    return None


def adj_closes(sym, key):
    out = {}
    for a, b in (("2009-01-01", "2017-12-31"), ("2018-01-01", str(date.today()))):
        d = g(f"historical-price-eod/dividend-adjusted?symbol={sym}&from={a}&to={b}", key)
        for r in d if isinstance(d, list) else []:
            v = r.get("adjClose") or r.get("close")
            if v:
                out[r["date"][:10]] = float(v)
        time.sleep(0.1)
    return out


def mcap_history(sym, key):
    out = {}
    for a, b in (("2010-01-01", "2014-12-31"), ("2015-01-01", "2020-12-31"), ("2021-01-01", str(date.today()))):
        d = g(f"historical-market-capitalization?symbol={sym}&from={a}&to={b}&limit=5000", key)
        for r in d if isinstance(d, list) else []:
            if r.get("marketCap"):
                out[r["date"][:10]] = float(r["marketCap"])
        time.sleep(0.1)
    return out


def fundamentals(sym, key):
    prof = g(f"profile?symbol={sym}", key) or []
    out = {"profile": prof[0] if isinstance(prof, list) and prof else {}}
    for name, path in (("inc", "income-statement"), ("bal", "balance-sheet-statement"),
                       ("cf", "cash-flow-statement"), ("rat", "ratios"), ("km", "key-metrics")):
        d = g(f"{path}?symbol={sym}&period=annual&limit=20", key)
        out[name] = d if isinstance(d, list) else []
        time.sleep(0.1)
    return out


def filed_by(rows, asof):
    out = {}
    for r in rows:
        fd = (r.get("filingDate") or r.get("acceptedDate") or "")[:10]
        if fd and fd <= asof and r.get("fiscalYear"):
            out[str(r["fiscalYear"])] = r
    return out


def mcap_on(mc, dates_sorted, asof):
    """Latest market cap on or before asof, within 7 calendar days."""
    import bisect
    i = bisect.bisect_right(dates_sorted, asof) - 1
    if i < 0:
        return None
    d = dates_sorted[i]
    if (date.fromisoformat(asof) - date.fromisoformat(d)).days > 7:
        return None
    return mc[d]


def mcap_from_filing(f, adj, asof):
    """Fallback market value: the latest filed fiscal year's year-end market cap (key-metrics),
    moved by the adjusted price change since that year-end (ignores buybacks in between)."""
    filed = filed_by(f["inc"], asof)
    if not filed:
        return None
    fy = sorted(filed)[-1]
    km = next((r for r in f["km"] if str(r.get("fiscalYear")) == fy), None)
    if not km or not km.get("marketCap") or not km.get("date"):
        return None
    ds = sorted(d for d in adj if d <= km["date"][:10])
    if not ds or asof not in adj:
        return None
    return float(km["marketCap"]) * adj[asof] / adj[ds[-1]]


def pit_checks(f, mcap, asof, price, t):
    """perfection.checks() on what was known at asof, or None."""
    inc = filed_by(f["inc"], asof)
    if len(inc) < 5 or not mcap:
        return None
    years = sorted(inc)[-10:]
    last = inc[years[-1]]
    fy = years[-1]
    bal = next((r for r in f["bal"] if str(r.get("fiscalYear")) == fy), {})
    cf = next((r for r in f["cf"] if str(r.get("fiscalYear")) == fy), {})
    rev, ni = last.get("revenue") or 0, last.get("netIncome")
    if not rev:
        return None
    ev = mcap + (bal.get("totalDebt") or 0) - (bal.get("cashAndCashEquivalents") or 0)
    eq, ebitda = bal.get("totalStockholdersEquity"), last.get("ebitda")
    fcf, ocf = cf.get("freeCashFlow"), cf.get("operatingCashFlow")

    def div(a, b):
        return a / b if a and b and b > 0 else None
    ttm = {"pe": div(mcap, ni), "pb": div(mcap, eq), "pfcf": div(mcap, fcf), "pocf": div(mcap, ocf),
           "ev_sales": div(ev, rev), "ev_ebitda": div(ev, ebitda),
           "ebitda_margin": (ebitda / rev) if ebitda is not None and rev else None,
           "roe": (ni / eq) if ni is not None and eq else None}
    hist = {}
    for r in f["rat"] + f["km"]:
        y = str(r.get("fiscalYear"))
        if y in years:
            hist.setdefault(y, {}).update(r)
    p = f["profile"]
    v = valuation.value({"symbol": None, "sector": p.get("sector"), "industry": p.get("industry"),
                         "price": price, "mcap": mcap, "ev": ev, "ttm": ttm,
                         "annual": [hist[y] for y in years if y in hist], "target_median": None})
    c = pf.checks(gap_pct=v["gap_pct"], gap_conf=v["confidence"], pfcf=ttm["pfcf"],
                  ev_sales=ttm["ev_sales"], growth_hist_pct=pf.revenue_cagr_pct(list(inc.values())),
                  ret_12m=t["ret_12m"], ext_200=t["ext_200"])
    c["gap_pct"], c["val_grade"], c["val_conf"] = v["gap_pct"], v["grade"], v["confidence"]
    return c


def bs_put(s, k, t, r, sig):
    if sig <= 0 or t <= 0:
        return max(k - s, 0.0)
    d1 = (math.log(s / k) + (r + sig * sig / 2) * t) / (sig * math.sqrt(t))
    d2 = d1 - sig * math.sqrt(t)
    n = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))  # noqa: E731
    return k * math.exp(-r * t) * n(-d2) - s * n(-d1)


def put_return(C, i, moneyness):
    """Return on premium of a PUT_DAYS put bought at close i, held to expiry (proxy)."""
    if i < 64 or i + PUT_DAYS >= len(C):
        return None
    lr = [math.log(C[j] / C[j - 1]) for j in range(i - 62, i + 1)]
    sig = statistics.stdev(lr) * math.sqrt(252) * IV_MULT
    s, k = 100.0, 100.0 * moneyness
    prem = bs_put(s, k, PUT_DAYS / 252, RATE, sig) * (1 + SPREAD)
    st = s * C[i + PUT_DAYS] / C[i]
    return max(k - st, 0.0) / prem - 1 if prem > 0 else None


def card_trade(C, i, s50_i, s200_i):
    """The card's exact rules (perfection.py, "the put"): buy at the NEXT session's close a put
    expiring 90 days out, strike 5% under the 50-day; sell at the first close above the
    20-session high at the signal, at or below the target (lower of the 200-day and 10% under
    the 50-day), or after 42 sessions (~30 days left). Black-Scholes on the prior 63 sessions'
    realized vol x 1.15, held constant; 5% of premium lost on each side to the spread."""
    e = i + 1
    if e < 64 or e + 42 >= len(C):
        return None
    lr = [math.log(C[j] / C[j - 1]) for j in range(e - 62, e + 1)]
    sig = statistics.stdev(lr) * math.sqrt(252) * IV_MULT
    T = 90 / 365
    k = s50_i * pf.STRIKE_BELOW
    prem = bs_put(C[e], k, T, RATE, sig) * (1 + SPREAD)
    lv = {"stop": max(C[i - 19:i + 1]), "target": min(s200_i, s50_i * pf.TARGET_MIN_DROP)}
    if prem <= 0:
        return None
    for d in range(1, 43):
        px = C[e + d]
        why = "stop" if px > lv["stop"] else "target" if px <= lv["target"] else "time" if d == 42 else None
        if why:
            val = bs_put(px, k, max(T - d / 252, 1e-6), RATE, sig) * (1 - SPREAD)
            return {"card_ret": val / prem - 1, "card_exit": why, "card_days": d}
    return None


def group_of(c):
    if c is None:
        return None
    return c["label"]


def stats_line(name, obs, field):
    """obs: list of dicts with 'month' and field. Month-clustered mean and t."""
    by_m = defaultdict(list)
    for o in obs:
        if o.get(field) is not None:
            by_m[o["month"]].append(o[field])
    if not by_m:
        return f"| {name} | 0 | - | - | - | - |"
    allv = [v for vs in by_m.values() for v in vs]
    mm = [statistics.mean(vs) for vs in by_m.values()]
    m, t = pf.mean_t(mm)
    neg = sum(1 for v in allv if v < 0) / len(allv)
    return (f"| {name} | {len(allv)} | {len(mm)} | {m * 100:+.2f}% | "
            f"{('%.1f' % t) if t is not None else '-'} | {neg:.0%} |")


def main():
    key = os.environ.get("FMP_API_KEY", "").strip() or sys.exit("FMP_API_KEY not set")
    pool = sorted(set(SP100_2018) | set(NDX100_2018))
    log = []
    spy = adj_closes("SPY", key)
    sd = sorted(spy)
    A, MC, F = {}, {}, {}
    for n, s in enumerate(pool):
        A[s] = adj_closes(s, key)
        MC[s] = mcap_history(s, key)
        F[s] = fundamentals(s, key)
        if n % 20 == 0:
            print("names", n, flush=True)
    DATA.mkdir(parents=True, exist_ok=True)

    month_ends = [sd[k] for k in range(len(sd) - 1) if sd[k][:7] != sd[k + 1][:7] and sd[k] >= FIRST_SIGNAL]
    panel, events = [], []
    for s in pool:
        a = A[s]
        if len(a) < 400:
            log.append(f"{s}: skipped ({len(a)} closes)")
            continue
        dates = [d for d in sd if d in a]
        C = [a[d] for d in dates]
        S = [spy[d] for d in dates]
        idx = {d: i for i, d in enumerate(dates)}
        mcd = sorted(MC[s])
        mc_fallback = [0]
        grade_at = {}
        for m in month_ends:
            i = idx.get(m)
            if i is None or i < 253:
                continue
            t = pf.trend(C[:i + 1])
            mc = mcap_on(MC[s], mcd, m) if mcd else None
            if mc is None:
                mc = mcap_from_filing(F[s], a, m)
                if mc is not None:
                    mc_fallback[0] += 1
            c = pit_checks(F[s], mc, m, C[i], t)
            grade_at[m] = c
            row = {"sym": s, "month": m, "state": t["state"], "label": group_of(c) or "UNGRADED"}
            if c:
                row.update(history=c["history"], implied=c["implied"], runup=c["runup"],
                           gap=c["gap_pct"], implied_g=c["implied_growth_pct"], plaus=c["plausible_growth_pct"])
            for h in HORIZONS:
                if i + h < len(C):
                    row[f"ex{h}"] = (C[i + h] / C[i]) - (S[i + h] / S[i])
                    row[f"raw{h}"] = C[i + h] / C[i] - 1
            panel.append(row)

        if mc_fallback[0]:
            log.append(f"{s}: market value from the last filing x price change on {mc_fallback[0]} month-ends "
                       "(FMP market-cap history missing)")
        # daily triggers; the grade in force is the latest month-end strictly before the day
        me_sorted = sorted(grade_at)
        k = -1
        s50, s200 = [None] * len(C), [None] * len(C)
        run50 = run200 = 0.0
        for i in range(len(C)):
            run50 += C[i] - (C[i - 50] if i >= 50 else 0)
            run200 += C[i] - (C[i - 200] if i >= 200 else 0)
            if i >= 49:
                s50[i] = run50 / 50
            if i >= 199:
                s200[i] = run200 / 200
        last_fire = {"T50": -999, "T20": -999}
        for i in range(260, len(C) - 1):
            d = dates[i]
            while k + 1 < len(me_sorted) and me_sorted[k + 1] < d:
                k += 1
            if k < 0 or d < FIRST_SIGNAL:
                continue
            c = grade_at[me_sorted[k]]
            if s200[i] is None or C[i] < s200[i]:
                continue
            fires = []
            if C[i] < s50[i] and C[i - 1] >= s50[i - 1] and \
                    sum(1 for j in range(i - 20, i) if C[j] >= s50[j]) >= 15:
                fires.append("T50")
            if C[i] < min(C[i - 20:i]):
                fires.append("T20")
            for trig in fires:
                if i - last_fire[trig] < COOLDOWN:
                    continue
                last_fire[trig] = i
                ev = {"sym": s, "date": d, "month": d[:7], "trigger": trig,
                      "label": group_of(c) or "UNGRADED"}
                for h in (21, 63):
                    if i + h < len(C):
                        ev[f"ex{h}"] = (C[i + h] / C[i]) - (S[i + h] / S[i])
                        ev[f"raw{h}"] = C[i + h] / C[i] - 1
                if i + 63 < len(C):
                    ev["mae63"] = max(C[i + 1:i + 64]) / C[i] - 1     # worst move against a short
                    ev["mfe63"] = min(C[i + 1:i + 64]) / C[i] - 1     # best move for a short
                ev["put_atm"] = put_return(C, i, 1.00)
                ev["put_otm5"] = put_return(C, i, 0.95)
                if trig == "T50":
                    ev.update(card_trade(C, i, s50[i], s200[i]) or {})
                events.append(ev)

    for name, rows in (("panel", panel), ("events", events)):
        keys = sorted({k for r in rows for k in r})
        with open(DATA / f"{name}.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=keys)
            w.writeheader()
            for r in rows:
                w.writerow({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})
    report(panel, events, log)


def report(panel, events, log):
    L = ["# Priced to perfection: has betting against it paid?", "",
         f"Run {time.strftime('%Y-%m-%d %H:%MZ', time.gmtime())} by perfection_backtest.py. "
         "Universe: S&P 100 + Nasdaq-100 as of end-2018. Point-in-time grades from annual filings "
         "(history, implied growth, run-up checks); the forward and analyst-target checks have no "
         "history and are not tested. Returns are vs SPY unless marked raw. t = month-clustered "
         "t-statistic. A negative excess return is what a short or put needs.", ""]
    groups = ("BEYOND PERFECTION", "PRICED FOR PERFECTION", "STRETCHED", "NONE")
    for pname, a, b in PERIODS:
        P = [r for r in panel if a <= r["month"] <= b]
        L += [f"## 1. Month-end panel, {pname}: forward return vs SPY by label", "",
              "| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |", "|---|---|---|---|---|---|"]
        L.append(stats_line("all graded", [r for r in P if r["label"] != "UNGRADED"], "ex63"))
        for gname in groups:
            L.append(stats_line(gname, [r for r in P if r["label"] == gname], "ex63"))
        L.append(stats_line("valuation flag (any of the top 3)", [r for r in P if r["label"] in groups[:3]], "ex63"))
        L.append(stats_line("run-up only, no valuation flag", [r for r in P if r["label"] == "NONE" and r.get("runup") in (True, "True")], "ex63"))
        L += [""]
        L += [f"### By trend state ({pname}), PRICED + BEYOND only vs everyone else", "",
              "| Group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |", "|---|---|---|---|---|---|"]
        for st in ("INTACT", "STALLING", "CRACKING", "BROKEN"):
            L.append(stats_line(f"P2P, {st}", [r for r in P if r["label"] in groups[:2] and r["state"] == st], "ex63"))
            L.append(stats_line(f"not flagged, {st}", [r for r in P if r["label"] == "NONE" and r["state"] == st], "ex63"))
        L += [""]
    for pname, a, b in PERIODS:
        E = [e for e in events if a <= e["date"] <= b]
        L += [f"## 2. Triggers, {pname}", "",
              "T50 = first close below the 50-day after an uptrend; T20 = close below the prior 20 "
              "sessions' lowest close. Both only while above the 200-day.", "",
              "| Trigger, group | Obs | Months | Mean 63d vs SPY | t | Share below SPY |", "|---|---|---|---|---|---|"]
        for trig in ("T50", "T20"):
            for gname, test in (("PRICED + BEYOND", lambda e: e["label"] in groups[:2]),
                                ("STRETCHED", lambda e: e["label"] == "STRETCHED"),
                                ("not flagged (control)", lambda e: e["label"] == "NONE")):
                L.append(stats_line(f"{trig}, {gname}", [e for e in E if e["trigger"] == trig and test(e)], "ex63"))
        L += ["", "| Trigger, group | Mean 21d vs SPY | Mean 63d raw | Median worst move against a short (63d) | "
              "Share squeezed +15% | Put ATM mean / median / win | Put 5% OTM mean / median / win |",
              "|---|---|---|---|---|---|---|"]
        for trig in ("T50", "T20"):
            for gname, test in (("PRICED + BEYOND", lambda e: e["label"] in groups[:2]),
                                ("not flagged (control)", lambda e: e["label"] == "NONE")):
                X = [e for e in E if e["trigger"] == trig and test(e)]
                if not X:
                    continue

                def mean(f):
                    v = [e[f] for e in X if e.get(f) is not None]
                    return statistics.mean(v) if v else float("nan")

                def put_cell(f):
                    v = [e[f] for e in X if e.get(f) is not None]
                    if not v:
                        return "-"
                    return f"{statistics.mean(v):+.0%} / {statistics.median(v):+.0%} / {sum(1 for x in v if x > 0) / len(v):.0%}"
                mae = [e["mae63"] for e in X if e.get("mae63") is not None]
                L.append(f"| {trig}, {gname} (n={len(X)}) | {mean('ex21') * 100:+.2f}% | {mean('raw63') * 100:+.2f}% | "
                         f"{(statistics.median(mae) * 100 if mae else float('nan')):+.1f}% | "
                         f"{(sum(1 for x in mae if x >= 0.15) / len(mae) if mae else 0):.0%} | "
                         f"{put_cell('put_atm')} | {put_cell('put_otm5')} |")
        L += [""]
    L += ["## 3. By year and by check (month-end panel, mean 63d vs SPY, pooled)", "",
          "| Year | PRICED for perfection | n | Not flagged | n |", "|---|---|---|---|---|"]
    for y in sorted({str(r["month"])[:4] for r in panel}):
        a_ = [r["ex63"] for r in panel if str(r["month"])[:4] == y and r.get("ex63") is not None
              and r["label"] in groups[:2]]
        b_ = [r["ex63"] for r in panel if str(r["month"])[:4] == y and r.get("ex63") is not None
              and r["label"] == "NONE"]
        if a_ and b_:
            L.append(f"| {y} | {statistics.mean(a_) * 100:+.2f}% | {len(a_)} | "
                     f"{statistics.mean(b_) * 100:+.2f}% | {len(b_)} |")
    L += ["", "| Check combination | Obs | Months | Mean 63d vs SPY | t | Share below SPY |",
          "|---|---|---|---|---|---|"]
    G = [r for r in panel if r["label"] != "UNGRADED"]
    for name, test in (("history only", lambda r: r.get("history") is True and r.get("implied") is not True),
                       ("implied growth only", lambda r: r.get("implied") is True and r.get("history") is not True),
                       ("history and implied", lambda r: r.get("history") is True and r.get("implied") is True),
                       ("valuation + run-up", lambda r: (r.get("history") is True or r.get("implied") is True)
                        and r.get("runup") is True),
                       ("no check at all", lambda r: not any(r.get(k) is True for k in ("history", "implied", "runup")))):
        L.append(stats_line(name, [r for r in G if test(r)], "ex63"))
    crash = []
    for name, test in (("PRICED for perfection", lambda r: r["label"] in groups[:2]),
                       ("not flagged", lambda r: r["label"] == "NONE")):
        X = [r["raw63"] for r in G if test(r) and r.get("raw63") is not None]
        if X:
            crash.append(f"{name} {sum(1 for x in X if x <= -0.20) / len(X):.1%} of {len(X)}")
    L += ["", "Share that fell 20% or more within 63 sessions: " + "; ".join(crash) + ".", ""]
    L += ["## 4. The card's exact rules (the routine's BUY / SELL lines), T50 only", "",
          "Buy the session after the close below the 50-day; a put ~90 days out, strike 5% under "
          "the 50-day; sell at the first close above the 20-session high (stop), at/below the lower "
          "of the 200-day and 10% under the 50-day (target), or after 42 sessions (time). Return on "
          "the premium paid, 5% spread each way, constant volatility (realized x 1.15).", "",
          "| Period, group | Trades | Mean | Median | Made money | Avg sessions held | Stop / target / time (share, mean) |",
          "|---|---|---|---|---|---|---|"]
    for pname, a, b in PERIODS:
        for gname, test in (("PRICED + BEYOND", lambda e: e["label"] in groups[:2]),
                            ("STRETCHED", lambda e: e["label"] == "STRETCHED"),
                            ("not flagged (control)", lambda e: e["label"] == "NONE")):
            X = [e for e in events if a <= e["date"] <= b and e["trigger"] == "T50" and test(e)
                 and e.get("card_ret") is not None]
            if not X:
                continue
            r = [e["card_ret"] for e in X]
            parts = []
            for why in ("stop", "target", "time"):
                y = [e["card_ret"] for e in X if e.get("card_exit") == why]
                parts.append(f"{len(y) / len(X):.0%} {statistics.mean(y):+.0%}" if y else "0%")
            L.append(f"| {pname}, {gname} | {len(X)} | {statistics.mean(r):+.0%} | {statistics.median(r):+.0%} | "
                     f"{sum(1 for x in r if x > 0) / len(r):.0%} | "
                     f"{statistics.mean(e['card_days'] for e in X):.0f} | {' / '.join(parts)} |")
    L += [""]
    if log:
        L += ["## Skipped", ""] + [f"- {x}" for x in log] + [""]
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--report":     # re-render from the saved CSVs
        def load(n):
            with open(DATA / f"{n}.csv") as fh:
                rows = list(csv.DictReader(fh))
            for r in rows:
                for k, v in list(r.items()):
                    if v == "":
                        r[k] = None
                    elif k not in ("sym", "month", "date", "state", "label", "trigger", "card_exit"):
                        try:
                            r[k] = float(v)
                        except ValueError:
                            r[k] = {"True": True, "False": False}.get(v, v)
            return rows
        report(load("panel"), load("events"), [])
    else:
        main()
