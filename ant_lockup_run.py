"""Anthropic (ANT) lock-up watch job: reads prices (FMP) and new SEC filings (EDGAR), resolves the
release schedule, writes ant_lockup_report.md and pushes a reminder to Ryan's phone when one is due.

Runs on the GitHub runner after every Bottom watch run (.github/workflows/ant-lockup-watch.yml), so
it draws nothing from the Claude usage allowance. Advisory only: no broker connection, no trading.
Engine and rules: ant_lockup.py. Schedule: ant_lockup.json. Spec: docs/ant-lockup.md.

  python3 ant_lockup_run.py                       normal run (needs FMP_API_KEY; SEC needs no key)
  python3 ant_lockup_run.py --offline --dry       no network, print the report and any push
  python3 ant_lockup_run.py --today 2026-12-14 --offline --dry   what would fire that day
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
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import ant_lockup as A

HERE = Path(__file__).resolve().parent
CFG = HERE / "ant_lockup.json"
STATE = HERE / "ant_lockup_state.json"
REPORT = HERE / "ant_lockup_report.md"
PUSH = HERE / "ant_lockup_push.txt"
ET = ZoneInfo("America/New_York")
FMP = "https://financialmodelingprep.com/stable"
SEC_UA = "stock-autopilot-research research@example.com"   # SEC asks for a contact; no personal data
SEED_BEFORE = "2026-12-01"   # filings before this were reviewed when the watch was set up
LINK = "https://github.com/Bart-AIG/stock-autopilot/blob/master/ant_lockup_report.md"
RANK = {"min": 0, "low": 1, "default": 2, "high": 3, "urgent": 4}


# ------------------------------------------------------------------ data

def get_json(url: str, headers: dict | None = None):
    err = "no response"
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers=headers or {})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err = f"HTTP {e.code}"
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            err = type(e).__name__
        time.sleep(2 + 3 * i)
    raise RuntimeError(err)


def fmp(path: str, key: str):
    try:
        return get_json(f"{FMP}/{path}&apikey={key}")
    except RuntimeError as e:   # the key never appears in the message
        raise RuntimeError(f"FMP {path.split('?')[0]}: {e}") from None


def bars(sym: str, key: str, today: date) -> list[dict]:
    rows = fmp(f"historical-price-eod/full?symbol={urllib.parse.quote(sym)}&from=2026-11-19&to={today}", key)
    rows = rows if isinstance(rows, list) else []
    return sorted(({"d": r["date"][:10], "c": float(r["close"]), "v": float(r.get("volume") or 0)}
                   for r in rows if isinstance(r, dict) and r.get("close")), key=lambda r: r["d"])


def live_price(key: str) -> float | None:
    q = fmp("quote?symbol=ANT", key)
    return float(q[0]["price"]) if isinstance(q, list) and q and q[0].get("price") else None


def fmp_earnings(key: str, today: date) -> list[str]:
    rows = fmp(f"earnings-calendar?from={today}&to={today + timedelta(days=60)}", key)
    return sorted({r["date"][:10] for r in rows if isinstance(r, dict) and r.get("symbol") == "ANT"
                   and isinstance(r.get("date"), str)}) if isinstance(rows, list) else []


def sec_filings(cik: str) -> list[dict]:
    j = get_json(f"https://data.sec.gov/submissions/CIK{cik}.json", {"User-Agent": SEC_UA})
    r = j.get("filings", {}).get("recent", {})
    keys = ("accessionNumber", "filingDate", "acceptanceDateTime", "form", "items", "primaryDocument",
            "primaryDocDescription")
    n = len(r.get("accessionNumber", []))
    return [{k: (r.get(k) or [""] * n)[i] for k in keys} for i in range(n)]


def filing_url(cik: str, f: dict) -> str:
    acc = f["accessionNumber"].replace("-", "")
    return f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc}/{f.get('primaryDocument', '')}"


def adv_millions(b: list[dict]) -> float | None:
    """Average daily volume over the last 20 sessions, leaving out the IPO day while there are
    later sessions to use (its volume was 2-6x any day since)."""
    vols = [r["v"] for r in b if r["v"] > 0]
    if len(vols) > 1:
        vols = vols[1:]
    vols = vols[-20:]
    return sum(vols) / len(vols) / 1e6 if vols else None


def close_before(b: list[dict], day: date) -> tuple[str, float] | None:
    prior = [r for r in b if r["d"] < day.isoformat()]
    return (prior[-1]["d"], prior[-1]["c"]) if prior else None


def last_close(b: list[dict], before: date) -> tuple[str, float] | None:
    rows = [r for r in b if r["d"] < before.isoformat()]
    return (rows[-1]["d"], rows[-1]["c"]) if rows else None


# ------------------------------------------------------------------ text

def remind_text(n: dict, rows: list[dict]) -> tuple[str, str]:
    r = n["tranche"]
    when = {0: "TODAY", 1: "NEXT SESSION"}.get(n["to_go"], f"in {n['to_go']} sessions")
    title = f"ANT unlock {when}: {A.fmt_m(r['shares_m'])} shares ({r['tier']} risk)"
    after = [x for x in rows if x["sort"] > r["sort"] and not x["released"]][:1]
    lines = [f"{when_long(r)}: {r['who']}.",
             A.release_line(r) + ".",
             f"Date: {r['basis']}."]
    if r["tier"] == A.HIGH:
        lines.append("One of the large releases. Past studies of IPO lock-ups: about -1.5% on average over the "
                     "3 days around expiry, more for VC-backed firms, with volume up ~40% for good. Holders can "
                     "sell UP TO this many; many will not.")
    if after:
        a = after[0]
        lines.append(f"Next after this: {A.when_text(a)}, {A.fmt_m(a['shares_m'])} ({a['tier']}).")
    lines.append("Advisory only, not a sell signal.")
    return title, "\n".join(lines)


def when_long(r: dict) -> str:
    return ("Sellable from " if not r.get("no_later_than") else "Sellable no later than ") + \
        (r["date"].strftime("%a %b %-d") if r["date"] else "an unset date")


def recap_text(n: dict, ant: list[dict], qqq: list[dict], today: date) -> tuple[str, str, dict]:
    r = n["tranche"]
    pre, post = close_before(ant, r["date"]), last_close(ant, today + timedelta(days=1))
    qpre, qpost = close_before(qqq, r["date"]), last_close(qqq, today + timedelta(days=1))
    rec = {"pre": pre, "post": post}
    if pre and post:
        chg = post[1] / pre[1] - 1
        rec["ant_pct"] = round(chg * 100, 2)
        rel = ""
        if qpre and qpost:
            qchg = qpost[1] / qpre[1] - 1
            rec["qqq_pct"] = round(qchg * 100, 2)
            rel = f" vs QQQ {qchg * 100:+.1f}%"
        title = f"ANT unlock recap ({r['date']:%b %-d}): {chg * 100:+.1f}%{rel}"
        body = (f"The {A.fmt_m(r['shares_m'])}-share release on {r['date']:%a %b %-d} ({r['tier']}): ANT "
                f"{pre[1]:.2f} ({pre[0]}) -> {post[1]:.2f} ({post[0]}), {chg * 100:+.1f}%{rel}.\n"
                f"Logged in the report so the next release can be judged against how this one went.")
    else:
        title = f"ANT unlock recap ({r['date']:%b %-d}): prices not available"
        body = "FMP returned no closes around the release; see the report."
    return title, body, rec


def event_text(n: dict) -> tuple[str, str]:
    big = max(n["tranches"], key=lambda r: r["shares_m"])
    src = {"override": "set from Anthropic's announcement", "sec": "from its SEC 8-K (Item 2.02)",
           "fmp": "from FMP's earnings calendar (may be an estimate until Anthropic announces)"}.get(n["source"], n["source"])
    title = f"ANT: {n['event']} results date known ({n['date']:%b %-d}); unlock {big['date']:%b %-d}"
    lines = [f"{n['event']} results release: {n['date']:%a %b %-d, %Y}, {src}. That sets these releases:"]
    for r in n["tranches"]:
        lines.append(f"- {A.when_text(r)}: {A.fmt_m(r['shares_m'])} ({r['tier']})")
    return title, "\n".join(lines)


def filing_text(new: list[tuple[str, dict]], cik: str) -> tuple[str, str, str]:
    kinds = {k for k, _ in new}
    if "supply" in kinds:
        title, prio = "ANT SEC filing: possible new share supply", "high"
    elif "sale_notice" in kinds:
        title, prio = "ANT SEC filing: insider notice of a planned sale (Form 144)", "default"
    elif "earnings" in kinds:
        title, prio = "ANT SEC filing: earnings release (8-K Item 2.02)", "default"
    else:
        title, prio = "ANT SEC filing", "low"
    why = {"supply": "offering or resale registration: shares can reach the market outside the lock-up table, "
                     "or an early release is being papered",
           "sale_notice": "an affiliate has filed notice that it intends to sell",
           "earnings": "results release: it can set the date of an earnings-linked unlock",
           "info": "check for a lock-up waiver or early release"}
    lines = [f"{f['form']} {f['filingDate']}{(' items ' + f['items']) if f.get('items') else ''}: {why[k]}. "
             f"{filing_url(cik, f)}" for k, f in new[:6]]
    if len(new) > 6:
        lines.append(f"... and {len(new) - 6} more in the report.")
    return title, "\n".join(lines), prio


def report(cfg: dict, rows: list[dict], state: dict, today: date, price: float | None, adv: float | None,
           notes: list[str], form4: int) -> str:
    tradable_m = A.tradable_now(rows, cfg)
    nxt = A.next_release(rows, today)
    out = [f"# Anthropic (ANT) lock-up watch, {today:%a %b %-d, %Y}", ""]
    px = f"${price:.2f}" if price else "n/a"
    out.append(f"Price {px} (IPO $83.00). Shares that can trade now: up to {A.fmt_m(tradable_m)} of "
               f"{A.fmt_m(cfg['shares_outstanding_m'])} outstanding. Average volume: "
               f"{(f'{adv:.0f}M' if adv else 'n/a')} shares a day.")
    if nxt:
        out.append(f"\n**Next release:** {A.when_text(nxt)}, {A.release_line(nxt)}. **Risk: {nxt['tier']}.** "
                   f"{nxt['who']}.")
    out += ["", "## Release schedule (prospectus ceilings)", "",
            "| # | Sellable from | Up to | % of tradable before | Days of volume | Risk | Who | Status |",
            "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        status = "released" if r["released"] else ("confirmed" if r["confirmed"] else
                                                   ("backstop date" if r.get("no_later_than") else "estimated"))
        if r["date"] is None:
            ev = cfg["events"][r.get("event") or "FY26"]
            when = f"tied to {ev['label']}, {ev['expected_text']}"
        else:
            when = A.when_text(r)
        dv = f"{r['days_volume']:.1f}" if r.get("days_volume") else "n/a"
        rec = state.get("recaps", {}).get(r["id"])
        if rec and rec.get("ant_pct") is not None:
            status += f"; ANT {rec['ant_pct']:+.1f}%" + (f" vs QQQ {rec['qqq_pct']:+.1f}%" if rec.get("qqq_pct") is not None else "")
        out.append(f"| {r['id']} | {when} | {A.fmt_m(r['shares_m'])} | {r['pct_of_float'] * 100:.0f}% | {dv} | "
                   f"{r['tier']} | {r['who']} | {status} |")
    out += ["", "## Other dates that can add supply", ""]
    for w in cfg.get("watch_dates", []):
        out.append(f"- **{w['date']}**{' (estimated)' if w.get('estimated') else ''}: up to {A.fmt_m(w['shares_m'])}. {w['what']}")
    out += ["- **Any time:** the underwriters (Goldman Sachs, Morgan Stanley) may release shares early, in whole or "
            "in part, and some releases trigger pro rata releases for other holders. The job pushes any new "
            "offering, resale registration, Form 144 or 8-K the day it appears on EDGAR."]
    seen = [f for f in state.get("filings_log", [])][-12:]
    if seen:
        out += ["", "## SEC filings flagged since the watch began", ""]
        out += [f"- {f['filingDate']} {f['form']}{(' items ' + f['items']) if f.get('items') else ''} ({f['kind']}): {f['url']}"
                for f in reversed(seen)]
    if form4:
        out.append(f"\nInsider Form 4 filings seen this run: {form4} (not pushed; on EDGAR).")
    out += ["", "## How to read this", "",
            "- Counts are the prospectus's **up to** ceilings. Holders may sell far less: employees sold less than "
            "offered in the April 2026 tender. The ceilings add up to more than today's shares outstanding because "
            "they include options and RSUs that vest during the period.",
            "- Risk tier is the release as a share of what can already trade: HIGH 40% or more, MEDIUM 10-40%, LOW "
            "under 10%. The two HIGH events are the FY26-results release (~1.7B) and the Q1-results or 180-day "
            "release (~3.0B, including the founders' first 29%).",
            "- Evidence: across 1,948 IPO lock-ups (1988-97), expiry brought a 3-day abnormal return of about -1.5% "
            "and a permanent ~40% rise in volume, larger when venture capital backed the firm (Field and Hanka, "
            "Journal of Finance, 2001). Known dates are partly priced in; the effect is an average, not a forecast.",
            "- Earnings-linked dates resolve from Anthropic's 8-K (Item 2.02) or FMP's calendar; a session sets "
            "`events.<EVENT>.override` in ant_lockup.json once Anthropic announces a date.",
            "", "Advisory only. The agent never trades the joint account."]
    if notes:
        out += ["", "Data notes: " + "; ".join(notes)]
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ main

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--today")
    ap.add_argument("--price", type=float)
    ap.add_argument("--adv", type=float, help="average daily volume, millions of shares")
    a = ap.parse_args()

    cfg = json.loads(CFG.read_text())
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    state.setdefault("sent", [])
    state.setdefault("recaps", {})
    state.setdefault("found", {})
    state.setdefault("filings_log", [])
    now = datetime.now(ET)
    today = date.fromisoformat(a.today) if a.today else now.date()
    key = os.environ.get("FMP_API_KEY", "")
    notes: list[str] = []
    ant: list[dict] = []
    qqq: list[dict] = []
    price, adv = a.price, a.adv
    filings: list[dict] = []

    if not a.offline:
        if key:
            try:
                ant = bars("ANT", key, today)
                qqq = bars("QQQ", key, today)
                adv = adv or adv_millions(ant)
            except RuntimeError as e:
                notes.append(str(e))
            try:
                price = price or live_price(key)
            except RuntimeError as e:
                notes.append(str(e))
            try:
                for ed in fmp_earnings(key, today):
                    for ev_key, ev in cfg["events"].items():
                        lo, hi = ev["window"]
                        if lo <= ed <= hi and state["found"].get(ev_key, {}).get("source") != "sec":
                            state["found"][ev_key] = {"date": ed, "timing": "amc", "source": "fmp"}
            except RuntimeError as e:
                notes.append(str(e))
        else:
            notes.append("no FMP_API_KEY: prices and the earnings calendar skipped")
        try:
            filings = sec_filings(cfg["cik"])
        except RuntimeError as e:
            notes.append(f"SEC EDGAR: {e}")
    if price is None and ant:
        price = ant[-1]["c"]

    for ev_key, v in A.earnings_from_filings(filings, cfg).items():
        state["found"][ev_key] = v

    rows = A.schedule(cfg, state["found"], today, price, adv)
    sent = set(state["sent"])
    pushes: list[tuple[str, str, str]] = []   # (title, body, priority)

    # New SEC filings. The first run marks everything filed before the setup date as seen.
    form4 = 0
    if filings:
        seen = set(state.get("sec_seen", []))
        if not seen:
            seen = {f["accessionNumber"] for f in filings if f["filingDate"] < SEED_BEFORE}
        new = []
        for f in filings:
            if f["accessionNumber"] in seen:
                continue
            seen.add(f["accessionNumber"])
            k = A.classify_filing(f["form"], f.get("items", ""))
            if f["form"] in ("4", "4/A"):
                form4 += 1
            if k:
                new.append((k, f))
                state["filings_log"].append({"filingDate": f["filingDate"], "form": f["form"],
                                             "items": f.get("items", ""), "kind": k,
                                             "url": filing_url(cfg["cik"], f)})
        state["sec_seen"] = sorted(seen)
        state["filings_log"] = state["filings_log"][-60:]
        if new:
            pushes.append(filing_text(new, cfg["cik"]))

    for n in A.date_found_notices(rows, cfg, state["found"], sent):
        t, b = event_text(n)
        pushes.append((t, b, "high" if any(x["tier"] == A.HIGH for x in n["tranches"]) else "default"))
        sent.add(n["key"])

    for n in A.due_notices(rows, today, sent):
        if n["kind"] == "recap":
            t, b, rec = recap_text(n, ant, qqq, today)
            if rec.get("ant_pct") is None and not a.offline:
                continue   # wait for prices rather than burn the recap
            state["recaps"][n["tranche"]["id"]] = {k: v for k, v in rec.items() if k in ("ant_pct", "qqq_pct")} | {
                "pre": rec.get("pre"), "post": rec.get("post")}
            pushes.append((t, b, "low"))
        else:
            t, b = remind_text(n, rows)
            pushes.append((t, b, A.PRIORITY[n["tranche"]["tier"]]))
        sent.add(n["key"])
        sent.update(n["suppress"])

    for n in A.watch_notices(cfg, today, sent):
        w = n["watch"]
        when = "TODAY" if n["to_go"] == 0 else f"in {n['to_go']} sessions"
        pushes.append((f"ANT supply date {when}: {w['date']}",
                       f"Up to {A.fmt_m(w['shares_m'])}. {w['what']}", "default"))
        sent.add(n["key"])
        sent.update(n["suppress"])

    if "intro" not in sent:
        up = [r for r in rows if not r["released"]][:6]
        lines = ["Lock-up watch is live. You get a push before each release (HIGH: 10, 3, 1 sessions "
                 "before and on the day; MEDIUM: 5, 1 and on the day; LOW: the session before), a recap "
                 "2 sessions after each HIGH/MEDIUM release, and same-day alerts for new SEC offerings, "
                 "resale registrations, Form 144 sale notices and 8-Ks. Next releases (up to):"]
        for r in up:
            when = A.when_text(r) if r["date"] else f"after {cfg['events'][r['event']]['label']} ({cfg['events'][r['event']]['expected_text']})"
            lines.append(f"- {when}: {A.fmt_m(r['shares_m'])}, {r['pct_of_float'] * 100:.0f}% of tradable ({r['tier']})")
        big = [r for r in rows if r["tier"] == A.HIGH and not r["released"]]
        if big:
            lines.append("The two big ones: " + "; ".join(
                f"{A.fmt_m(r['shares_m'])} " + (("by " + r['date'].strftime('%b %-d, %Y') + " at the latest (earlier if "
                + cfg['events'][r['event']]['label'] + " come first)") if r.get('no_later_than') else
                ("on " + A.when_text(r)) if r['date'] else "2 sessions after " + cfg['events'][r['event']]['label'])
                for r in big[:2]) + ".")
        pushes.append(("ANT lock-up watch is live: next release "
                       + (A.when_text(up[0]) if up and up[0]["date"] else "TBD"), "\n".join(lines), "default"))
        sent.add("intro")

    title, body, prio = "", "", "min"
    if pushes:
        pushes.sort(key=lambda p: -RANK[p[2]])
        title = pushes[0][0] + (f" (+{len(pushes) - 1} more)" if len(pushes) > 1 else "")
        body = "\n\n".join(f"{t}\n{b}" if i else b for i, (t, b, _p) in enumerate(pushes))
        prio = pushes[0][2]

    text = report(cfg, rows, state, today, price, adv, notes, form4)
    day_changed = state.get("last_report_day") != today.isoformat()
    write = bool(pushes) or day_changed or not REPORT.exists()
    state["sent"] = sorted(sent)
    state["last_report_day"] = today.isoformat()
    state["last_run_utc"] = datetime.now(ZoneInfo("UTC")).strftime("%Y-%m-%dT%H:%MZ")

    if a.dry:
        print(text)
        print("--- push ---" if pushes else "--- no push ---")
        if pushes:
            print(f"[{prio}] {title}\n{body}")
        return 0
    if write:
        REPORT.write_text(text)
        STATE.write_text(json.dumps(state, indent=1) + "\n")
    if pushes:
        PUSH.write_text(body + f"\n\nFull schedule: {LINK}\n")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as fh:
            fh.write(f"notify={'true' if pushes else 'false'}\npriority={prio}\ntitle={title}\n")
    print(f"ant lockup: {len(pushes)} push(es); wrote={write}; notes={notes}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
