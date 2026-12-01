"""Perfection watch job: which names are priced to perfection or beyond, and at what price a short
or a put would have the trend on its side. Advisory only: no broker connection, no orders.

Runs on a GitHub runner after every Bottom watch run (.github/workflows/perfection-watch.yml).
  - The first run after each close (or, failing that, the next morning's first run) does the full
    refresh: valuation inputs and a year of daily closes for every name in the universe (the
    report's universe, the joint holdings and the sleeves' picks), graded by perfection.py.
  - Every other run re-quotes only the listed names and checks the live price against the trigger.
Pushes (perfection.events): a name newly PRICED / BEYOND, a listed name trading below its trigger
(heads-up, once per name per day), a listed name CLOSING below it, a name dropping off the list,
and a Monday digest. Spec and rules: docs/perfection-watch.md.

  python3 perfection_watch_run.py           normal run (needs FMP_API_KEY)
  python3 perfection_watch_run.py --dry     print the report and the push, write nothing
  python3 perfection_watch_run.py --force   full refresh even if this close is already graded
  python3 perfection_watch_run.py --only NVDA,WMT   refresh just these names (testing)
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import disruption
import perfection as pf
import valuation

HERE = Path(__file__).resolve().parent
BASE = "https://financialmodelingprep.com/stable"
ET, CT = ZoneInfo("America/New_York"), ZoneInfo("America/Chicago")
STATE, REPORT, PUSH = HERE / "perfection_watch.json", HERE / "perfection_watch_report.md", HERE / "perfection_watch_push.txt"
REPORT_URL = "https://github.com/Bart-AIG/stock-autopilot/blob/master/perfection_watch_report.md"
SKIP = {"SPY", "QQQ", "IWM", "DIA", "QQQI", "SOXL", "AAOX", "SPCX", "TQQQ", "QLD", "UPRO", "SOXX", "SMH"}
CLOSES_DAYS = 420            # calendar days of closes: 253+ sessions for the 12-month return
EVIDENCE = ("**Evidence (perfection_results.md, S&P 100 + Nasdaq-100, 2012-2026): betting against these "
            "names LOST money.** Flagged names beat SPY by +1.7% a quarter on average (13 of 15 years) and "
            "fell 20%+ in a quarter less often than unflagged names. After a close below the 50-day they "
            "still beat SPY (+1.4%), and a modeled 3-month put lost 44% of its premium on average, paying "
            "off 18% of the time. Read this list as where expectations are highest, not as a short list.")


# ------------------------------------------------------------------ data

def fmp(path, key):
    url = f"{BASE}/{path}{'&' if '?' in path else '?'}apikey={key}"
    err = "no response"
    for i in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err = f"HTTP {e.code}"
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            err = type(e).__name__
        time.sleep(2 + 3 * i)
    print(f"::warning::FMP request failed ({err}): {path.split('?')[0]}")
    return None


def closes(sym, key, today):
    rows = fmp(f"historical-price-eod/light?symbol={urllib.parse.quote(sym)}"
               f"&from={today - timedelta(days=CLOSES_DAYS)}&to={today}", key)
    rows = rows if isinstance(rows, list) else []
    rows = sorted((r for r in rows if isinstance(r, dict) and (r.get("price") or r.get("close"))),
                  key=lambda r: r["date"])
    return [r["date"][:10] for r in rows], [float(r.get("price") or r.get("close")) for r in rows]


def quote(sym, key):
    q = fmp(f"quote?symbol={urllib.parse.quote(sym)}", key)
    return float(q[0]["price"]) if isinstance(q, list) and q and q[0].get("price") else None


def earnings_dates(key, today):
    rows = fmp(f"earnings-calendar?from={today}&to={today + timedelta(days=60)}", key)
    out = {}
    for r in rows if isinstance(rows, list) else []:
        s, d = r.get("symbol"), (r.get("date") or "")[:10]
        if s and d and (s not in out or d < out[s]):
            out[s] = d
    return out


def universe():
    import analyze
    syms = list(analyze.UNIVERSE)
    try:
        syms += json.loads((HERE / "watchlist_joint.json").read_text())["symbols"]
    except (OSError, ValueError, KeyError):
        pass
    syms += sleeve_picks()
    return [s for s in dict.fromkeys(syms) if s and s not in SKIP]


def joint_held():
    try:
        return set(json.loads((HERE / "watchlist_joint.json").read_text())["symbols"])
    except (OSError, ValueError, KeyError):
        return set()


def sleeve_picks():
    try:
        st = json.loads((HERE / "sleeves_state.json").read_text())
        return [p["symbol"] for p in st.get("picks", []) if p.get("symbol")] + ["QLD"]
    except (OSError, ValueError, KeyError):
        return []


# ------------------------------------------------------------------ grading one name

def grade(sym, inp, dates, cl, today):
    """perfection.checks + trend + levels for one name, as a JSON-able dict, or None."""
    t = pf.trend(cl)
    if t is None or not inp.get("sector"):
        return None
    v = valuation.value(inp)
    d = disruption.score(inp.get("income") or [], inp.get("estimates") or [], v["profile"], v)
    fwd = valuation.forward_target(inp, v, today) or {}
    price = pf._f(inp.get("price")) or t["close"]
    tc = pf._f(inp.get("target_consensus")) or pf._f(inp.get("target_median"))
    ttm = inp.get("ttm") or {}
    c = pf.checks(gap_pct=v["gap_pct"], gap_conf=v["confidence"], pfcf=ttm.get("pfcf"),
                  ev_sales=ttm.get("ev_sales"), growth_fwd_pct=(d.get("metrics") or {}).get("fwd_growth_pct"),
                  growth_hist_pct=pf.revenue_cagr_pct(inp.get("income") or []),
                  fwd_upside_pct=fwd.get("upside_pct"), fwd_conf=fwd.get("confidence"),
                  street_upside_pct=(tc / price - 1) * 100 if tc and price else None,
                  price=price, target_high=inp.get("target_high"),
                  ret_12m=t["ret_12m"], ext_200=t["ext_200"])
    lv = pf.levels(t, fair=v.get("fair"), street_target=tc, fwd_target=fwd.get("target"))
    return {"sym": sym, "label": c["label"], "score": c["score"], "measured": c["measured"],
            "checks": {k: c[k] for k in pf.KEYS}, "beyond": c["beyond"], "notes": c["notes"],
            "implied_growth_pct": c["implied_growth_pct"], "plausible_growth_pct": c["plausible_growth_pct"],
            "val_grade": v["grade"], "val_conf": v["confidence"], "gap_pct": v["gap_pct"],
            "profile": v["profile"], "sector": inp.get("sector"),
            "price": round(price, 2), "last_close": round(t["close"], 2), "last_close_date": dates[-1],
            "state": t["state"], "sma50": round(t["sma50"], 2), "sma200": round(t["sma200"], 2),
            "above50_20": t["above50_20"],
            "above": [[dates[j], cl[j] >= sum(cl[j - 49:j + 1]) / 50] for j in range(len(cl) - 25, len(cl))],
            "tail": [[dates[j], round(cl[j], 2), round(sum(cl[j - 49:j + 1]) / 50, 2)]
                     for j in range(len(cl) - 5, len(cl))],
            "ret_12m_pct": round(t["ret_12m"] * 100, 1) if t["ret_12m"] is not None else None,
            "ext_200_pct": round((t["ext_200"] - 1) * 100, 1),
            "target_consensus": tc, "target_high": pf._f(inp.get("target_high")),
            "fwd_target": fwd.get("target"), "fair": v.get("fair"), "levels": lv}


def refresh(names, key, today, final=True):
    """Grades every name on COMPLETED sessions: before the close FMP's daily series carries
    today's running bar, which is dropped so the levels and flags are as of the last close."""
    out, failed = {}, []
    for n, s in enumerate(names):
        inp = valuation.fetch_inputs(s, key, pause=0.15)
        ds, cl = closes(s, key, today)
        if not final and ds and ds[-1] == today.isoformat():
            ds, cl = ds[:-1], cl[:-1]
        g = grade(s, inp, ds, cl, today.isoformat()) if inp and len(cl) >= 253 else None
        if g:
            out[s] = g
        else:
            failed.append(s)
        if n % 25 == 0:
            print(f"graded {n}/{len(names)}", flush=True)
    return out, failed


# ------------------------------------------------------------------ report and push

def checks_cell(g):
    return " ".join(k[0].upper() if g["checks"].get(k) else ("." if g["checks"].get(k) is False else "?")
                    for k in pf.KEYS)


def obj_cell(lv):
    return "; ".join(f"{o['name']} {o['price']:g} ({o['pct']:+.0f}%)" for o in lv["objectives"][:3]) or "-"


def tags(s, held, sleeve, ern):
    t = []
    if s in held:
        t.append("HELD joint")
    if s in sleeve:
        t.append("SLEEVE LONG")
    if ern.get(s):
        t.append(f"ERN {ern[s]}")
    return ", ".join(t)


def render(names, live, when, final, held, sleeve, ern, failed):
    listed = sorted((g for g in names.values() if pf.rank(g["label"]) <= 1),
                    key=lambda g: (pf.rank(g["label"]), -g["score"], g["sym"]))
    stretched = sorted((g for g in names.values() if g["label"] == "STRETCHED"), key=lambda g: g["sym"])
    L = [f"# Perfection watch: {when}", "",
         f"{len(listed)} names priced for perfection or beyond, {len(stretched)} stretched, "
         f"out of {len(names)} graded. Prices {'at the close' if final else 'live'}. Advisory only: "
         "the agent places no short or put. " + EVIDENCE, "",
         "Checks: H history (25%+ above its own 10-yr valuation), I implied growth (price needs more "
         "growth than shown or expected), F forward (10%+ above next year's numbers at its own "
         "multiples), S Street (at or above the consensus target), R run-up. `.` = no, `?` = not "
         "measurable.", "",
         "Levels: **Trigger** = a CLOSE below the 50-day average, the point the trend turns (a bet "
         "against an INTACT name is a bet against the trend). **Invalidation** = a close above the "
         "20-session high: step aside. Objectives are where the move could run to.", ""]
    def px_of(g):
        return live.get(g["sym"]) or g["price"]
    trig = [g for g in listed if px_of(g) < g["levels"]["trigger"]]
    fresh = [g for g in trig if px_of(g) >= g["sma200"]]
    late = [g for g in trig if px_of(g) < g["sma200"]]
    for title, rows, note in (
            ("Trend has turned: below the 50-day, still above the 200-day", fresh,
             "The turn this watch waits for. The backtest still found these beat SPY on average."),
            ("Already below the 200-day: late", late,
             "The move is under way. A new short or put here is chasing (the 2026-08-10 ZTS put).")):
        if not rows:
            continue
        L += [f"## {title}", "", note, "",
              "| Name | Label | Price | Trigger (50d) | 200-day | Invalidation | Objectives | Tags |",
              "|---|---|---|---|---|---|---|---|"]
        for g in rows:
            px, lv = px_of(g), g["levels"]
            L.append(f"| {g['sym']} | {g['label']} | {px:g} | {lv['trigger']:g} | {g['sma200']:g} | "
                     f"{lv['invalidation']:g} ({(lv['invalidation'] / px - 1) * 100:+.0f}%) | {obj_cell(lv)} | "
                     f"{tags(g['sym'], held, sleeve, ern)} |")
        L += [""]
    L += ["## Priced for perfection or beyond", "",
          "| Name | Label | Checks | Why | Price | Trend | Trigger (50d) | Alt trigger (20d low) | "
          "Invalidation | Objectives | Tags |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    # Trend is the state at the last close; Price is live
    for g in listed:
        px, lv = live.get(g["sym"]) or g["price"], g["levels"]
        L.append(f"| {g['sym']} | {g['label']} | `{checks_cell(g)}` | {'; '.join(g['notes'])} | {px:g} | "
                 f"{g['state']} | {lv['trigger']:g} ({(lv['trigger'] / px - 1) * 100:+.0f}%) | "
                 f"{lv['trigger_alt']:g} ({(lv['trigger_alt'] / px - 1) * 100:+.0f}%) | {lv['invalidation']:g} | "
                 f"{obj_cell(lv)} | {tags(g['sym'], held, sleeve, ern)} |")
    if not listed:
        L.append("| none | | | | | | | | | | |")
    L += ["", "## Stretched (one valuation check only)", "",
          ", ".join(f"{g['sym']} ({'; '.join(g['notes'][:1])}{'; ' + tags(g['sym'], held, sleeve, ern) if tags(g['sym'], held, sleeve, ern) else ''})"
                    for g in stretched) or "none", "",
          "## Before acting on any line", "",
          "1. A label is not an entry. Wait for a close below the trigger; until then the trend is "
          "on the other side.",
          "2. `HELD joint` names are trim or protect decisions in the joint account, not shorts. "
          "`SLEEVE LONG` names are held long by the agentic sleeves: a short against them cancels the "
          "sleeve.",
          "3. Puts: quote the monthly expiry at the delta you would actually buy. `ERN` inside the "
          "expiry means paying for the earnings move. Run the HARD RULE 7 news check.",
          "4. Shorts need a margin account and a borrow; losses are unlimited. The agentic account "
          "may not short (no margin borrowing) or open options without a live Ryan turn.", ""]
    if failed:
        L += [f"_Not graded this refresh ({len(failed)}): {', '.join(sorted(failed))}_", ""]
    return "\n".join(L) + "\n"


def push_text(evs, names, live):
    lines = []
    for e in evs:
        g = names.get(e["sym"]) or {}
        lv = g.get("levels") or {}
        px = live.get(e["sym"]) or g.get("price")
        extra = ""
        if e["kind"] in ("trigger", "heads_up") and lv:
            extra = f" | price {px:g}, invalidation {lv['invalidation']:g}, objectives {obj_cell(lv)}"
        elif e["kind"] == "listed" and lv:
            extra = f" | {'; '.join(g.get('notes', [])[:2])} | trigger {lv['trigger']:g} ({g.get('state')})"
        lines.append(e["text"] + extra)
    return "\n".join(lines) + f"\nReport: {REPORT_URL}\n"


def last_close_session(now):
    d = now.date()
    if d.weekday() < 5 and (now.hour, now.minute) >= (16, 5):
        return d
    d -= timedelta(days=1)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    key = os.environ.get("FMP_API_KEY", "").strip() or sys.exit("ERROR: FMP_API_KEY is not set")
    now = datetime.now(ET)
    today = now.date()
    try:
        state = json.loads(STATE.read_text())
    except (OSError, ValueError):
        state = {}
    session = last_close_session(now).isoformat()
    final = today.weekday() >= 5 or (now.hour, now.minute) >= (16, 5)
    held, sleeve = joint_held(), set(sleeve_picks())

    need = a.force or a.only or state.get("graded_close") != session or not state.get("names")
    failed = state.get("failed", [])
    if need:
        syms = [s.strip().upper() for s in a.only.split(",") if s.strip()] or universe()
        names, failed = refresh(syms, key, today, final=final)
        if a.only:
            names = {**state.get("names", {}), **names}
        elif len(names) < 0.6 * len(syms):
            print(f"::error::only {len(names)} of {len(syms)} names graded; keeping the last state")
            _output(False, "default", "")
            return 1
    else:
        names = state["names"]
    ern = earnings_dates(key, today) if need else state.get("earnings", {})
    live = {}
    for s, g in names.items():
        if pf.rank(g["label"]) <= 1:
            q = quote(s, key)
            if q:
                live[s] = q

    cur = {s: {"label": g["label"], "trigger": g["levels"]["trigger"],
               "below_trigger": (live.get(s) or g["price"]) < g["levels"]["trigger"]} for s, g in names.items()}
    prev = state.get("pushed", {})
    evs = pf.events(prev, cur, final=final) if prev else []
    heads = state.get("heads_up", {})
    evs = [e for e in evs if not (e["kind"] == "heads_up" and heads.get(e["sym"]) == today.isoformat())]
    first = not prev
    digest = today.weekday() == 0 and state.get("digest_date") != today.isoformat() and not final

    new_pushed = {}
    for s, c in cur.items():
        p = prev.get(s, {})
        new_pushed[s] = {"label": c["label"],
                         "below_trigger": c["below_trigger"] if (final or first) else p.get("below_trigger", False)}
    for e in evs:
        if e["kind"] == "heads_up":
            heads[e["sym"]] = today.isoformat()

    when = datetime.now(CT).strftime("%-I:%M %p CT %a %b %-d").replace("AM", "am").replace("PM", "pm")
    report = render(names, live, when, final, held, sleeve, ern, failed)
    notify, prio, title = False, "default", ""
    if first or digest:
        listed = [g for g in names.values() if pf.rank(g["label"]) <= 1]
        notify, title = True, f"Perfection watch: {len(listed)} names priced for perfection" + (" (weekly)" if digest else "")
        body = "\n".join(f"{g['sym']} {g['label']} | {g['state']} | trigger {g['levels']['trigger']:g}"
                         for g in sorted(listed, key=lambda g: (pf.rank(g['label']), g['sym']))[:20])
        push = body + f"\nReport: {REPORT_URL}\n"
    elif evs:
        notify = True
        kinds = {e["kind"] for e in evs}
        prio = "high" if "trigger" in kinds else "default"
        title = "Perfection watch: " + ("trend turned on " if kinds & {"trigger", "heads_up"} else "") + \
            ", ".join(e["sym"] for e in evs[:6])
        push = push_text(evs, names, live)
    else:
        push = ""
    print(report)
    print("-" * 60, "\nPUSH:", notify, title, "\n" + push)
    if a.dry:
        return 0
    STATE.write_text(json.dumps({"graded_close": session if not a.only else state.get("graded_close"),
                                 "refreshed_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ") if need else state.get("refreshed_utc"),
                                 "last_run_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
                                 "failed": failed, "earnings": ern, "pushed": new_pushed, "heads_up": heads,
                                 "digest_date": today.isoformat() if digest else state.get("digest_date"),
                                 "names": dict(sorted(names.items()))}, indent=1) + "\n")
    REPORT.write_text(report)
    PUSH.write_text(push)
    _output(notify, prio, title)
    return 0


def _output(notify, priority, title):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a") as fh:
            fh.write(f"notify={'true' if notify else 'false'}\npriority={priority}\ntitle={title}\n")


if __name__ == "__main__":
    sys.exit(main())
