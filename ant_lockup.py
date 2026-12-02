"""Anthropic (ANT) lock-up release watch: when locked pre-IPO shares become sellable, how big
each release is against the shares already trading, and when to remind Ryan.

Pure functions, no network. The schedule (ant_lockup.json) is copied from the final prospectus
(424B4 filed 2026-11-19); this module only resolves its triggers to dates and does arithmetic.
Spec and source text: docs/ant-lockup.md. Ryan, live turn 2026-11-30: alert and remind him each
time more pre-IPO shares can be sold, with the riskier (bigger) releases flagged.

Date rules, as the prospectus writes them:
  days_after_prospectus N  the Nth calendar day after the prospectus date; if not a trading day,
                           the next trading day (6:00 AM ET).
  second_session_after E   the second full trading day on Nasdaq following event E's release.
                           A release before the open counts that day as the first full day.
  days_after_event E, N    the Nth calendar day after event E's release date, rolled forward.
  after_close_day N        free after the close of the Nth day (the last trading day on or before
                           it), so the first session that can sell is the next one.
  earlier_of a, b          whichever resolves first; while a is unknown, b is a "no later than".

Risk tier = the release's ceiling as a share of the shares that could already trade:
  HIGH >= 40%, MEDIUM >= 10%, LOW below. Days of volume is shown beside it, not used for the tier.
The ceilings are maxima. Holders may sell much less (employees sold less than offered in the
April 2026 tender), and the ceilings add up to more than today's shares outstanding because they
include options and RSUs that vest during the period.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta

from sleeves import HOLIDAYS

HIGH, MEDIUM, LOW = "HIGH", "MEDIUM", "LOW"
TIER_CUTS = ((0.40, HIGH), (0.10, MEDIUM))
LEADS = {HIGH: (10, 3, 1, 0), MEDIUM: (5, 1, 0), LOW: (1,)}   # trading sessions before the date
RECAP_AFTER = 2          # sessions after a HIGH/MEDIUM release: report how the stock took it
RECAP_WINDOW = 5         # a missed recap is dropped after this many sessions
PRIORITY = {HIGH: "high", MEDIUM: "default", LOW: "low"}

SUPPLY_FORMS = ("S-1", "S-1/A", "S-3", "S-3/A", "S-3ASR", "424B1", "424B2", "424B3", "424B4",
                "424B5", "424B7", "FWP", "S-1MEF", "POSASR")
SALE_NOTICE_FORMS = ("144",)
INFO_FORMS = ("8-K", "8-K/A", "S-8", "SC 13D", "SC 13D/A", "SC 13G", "SC 13G/A", "SCHEDULE 13D",
              "SCHEDULE 13G", "SCHEDULE 13D/A", "SCHEDULE 13G/A")


# ------------------------------------------------------------------ calendar

def d(s: str) -> date:
    return date.fromisoformat(s)


def is_session(x: date) -> bool:
    return x.weekday() < 5 and x.isoformat() not in HOLIDAYS


def roll_forward(x: date) -> date:
    while not is_session(x):
        x += timedelta(days=1)
    return x


def roll_back(x: date) -> date:
    while not is_session(x):
        x -= timedelta(days=1)
    return x


def next_session(x: date) -> date:
    return roll_forward(x + timedelta(days=1))


def shift_sessions(x: date, n: int) -> date:
    """The trading session n sessions after (n > 0) or before (n < 0) session x."""
    step = 1 if n > 0 else -1
    for _ in range(abs(n)):
        x += timedelta(days=step)
        while not is_session(x):
            x += timedelta(days=step)
    return x


def sessions_between(a: date, b: date) -> int:
    """Trading sessions after a, up to and including b (negative if b is before a)."""
    if b == a:
        return 0
    lo, hi, sign = (a, b, 1) if b > a else (b, a, -1)
    n, x = 0, lo
    while x < hi:
        x += timedelta(days=1)
        if is_session(x):
            n += 1
    return sign * n


def second_full_session(release: date, timing: str | None) -> date:
    first = release if (timing == "bmo" and is_session(release)) else next_session(release)
    return next_session(first)


# ------------------------------------------------------------------ events and tranches

def event_date(cfg: dict, key: str, found: dict) -> tuple[date | None, str | None, str]:
    """Release date of an earnings event: the config override (set by a live session once
    Anthropic announces), else the date the job found (SEC 8-K Item 2.02, or FMP's calendar).
    Returns (date, timing, source)."""
    ev = cfg["events"][key]
    if ev.get("override"):
        return d(ev["override"]), ev.get("override_timing") or "amc", "override"
    f = found.get(key) or {}
    if f.get("date"):
        return d(f["date"]), f.get("timing") or "amc", f.get("source", "found")
    return None, None, "unknown"


def resolve_rule(rule: dict, cfg: dict, found: dict) -> dict:
    """{'date', 'basis', 'confirmed', 'no_later_than'}; date None when its event is unknown."""
    t = rule["type"]
    pdate = d(cfg["prospectus_date"])
    if t == "date":
        return {"date": d(rule["date"]), "basis": "fixed date", "confirmed": True, "no_later_than": False}
    if t == "days_after_prospectus":
        x = roll_forward(pdate + timedelta(days=rule["days"]))
        return {"date": x, "basis": f"day {rule['days']} after the prospectus", "confirmed": True,
                "no_later_than": False}
    if t == "after_close_day":
        last = roll_back(pdate + timedelta(days=rule["days"]))
        return {"date": next_session(last), "basis": f"after the close on day {rule['days']} ({last})",
                "confirmed": True, "no_later_than": False}
    if t in ("second_session_after", "days_after_event"):
        ed, timing, src = event_date(cfg, rule["event"], found)
        label = cfg["events"][rule["event"]]["label"]
        if ed is None:
            return {"date": None, "basis": f"{label}: date not announced", "confirmed": False,
                    "no_later_than": False, "event": rule["event"]}
        if t == "second_session_after":
            x = second_full_session(ed, timing)
            basis = f"2nd full session after {label} ({ed}, {src})"
        else:
            x = roll_forward(ed + timedelta(days=rule["days"]))
            basis = f"day {rule['days']} after {label} ({ed}, {src})"
        return {"date": x, "basis": basis, "confirmed": src in ("override", "sec"), "no_later_than": False,
                "event": rule["event"]}
    if t == "earlier_of":
        a, b = resolve_rule(rule["a"], cfg, found), resolve_rule(rule["b"], cfg, found)
        if a["date"] is None:
            return {**b, "no_later_than": True, "basis": f"{a['basis']}; no later than {b['basis']}",
                    "event": a.get("event")}
        return a if a["date"] <= b["date"] else b
    raise ValueError(f"unknown rule type {t}")


def sort_date(r: dict, tr: dict, cfg: dict) -> date:
    """Order unresolved tranches by their event's expected date so the float math runs in order."""
    if r["date"] is not None:
        return r["date"]
    rule = tr["rule"]
    if rule["type"] == "earlier_of":
        rule = rule["a"]
    exp = d(cfg["events"][rule["event"]]["expected"])
    return exp + timedelta(days=rule.get("days", 2))


def tier_of(pct: float) -> str:
    for cut, name in TIER_CUTS:
        if pct >= cut:
            return name
    return LOW


def schedule(cfg: dict, found: dict, today: date, price: float | None = None,
             adv_m: float | None = None) -> list[dict]:
    """Every tranche resolved, in date order, with the float before it, its share of that float,
    the risk tier, its dollar value at `price`, and days of average volume."""
    rows = []
    for tr in cfg["tranches"]:
        r = resolve_rule(tr["rule"], cfg, found)
        rows.append({**tr, **r, "sort": sort_date(r, tr, cfg)})
    rows.sort(key=lambda x: (x["sort"], x["id"]))
    tradable = cfg["ipo_shares_m"]
    for r in rows:
        r["float_before_m"] = tradable
        r["pct_of_float"] = r["shares_m"] / tradable
        r["tier"] = tier_of(r["pct_of_float"])
        r["value_bn"] = (r["shares_m"] * price / 1000.0) if price else None
        r["days_volume"] = (r["shares_m"] / adv_m) if adv_m else None
        r["released"] = r["date"] is not None and r["date"] <= today
        tradable += r["shares_m"]
        r["float_after_m"] = tradable
    return rows


def tradable_now(rows: list[dict], cfg: dict) -> float:
    return cfg["ipo_shares_m"] + sum(r["shares_m"] for r in rows if r["released"])


def next_release(rows: list[dict], today: date) -> dict | None:
    up = [r for r in rows if not r["released"]]
    return up[0] if up else None


# ------------------------------------------------------------------ reminders

def due_notices(rows: list[dict], today: date, sent: set[str]) -> list[dict]:
    """Reminders due on `today` that have not been sent. For each release with a known date, the
    lead points (sessions before) for its tier; only the most recent due point fires, so a missed
    run never sends a stale "in 10 sessions" after the 3-session one. Plus a recap two sessions
    after a HIGH or MEDIUM release. Returns [{'key', 'tranche', 'lead', 'kind', 'suppress'}]."""
    out = []
    for r in rows:
        x = r["date"]
        if x is None:
            continue
        leads = LEADS[r["tier"]]
        if today <= x:
            to_go = sessions_between(today, x)   # on a weekend, Monday counts as 1
            due = [L for L in leads if to_go <= L]
            if not due:
                continue
            L = min(due)
            key = f"{r['id']}:L{L}"
            if key in sent:
                continue
            out.append({"key": key, "tranche": r, "lead": L, "to_go": to_go, "kind": "remind",
                        "suppress": [f"{r['id']}:L{k}" for k in leads if k > L]})
        elif r["tier"] in (HIGH, MEDIUM):
            after = sessions_between(x, today)
            key = f"{r['id']}:recap"
            if RECAP_AFTER <= after <= RECAP_WINDOW and key not in sent:
                out.append({"key": key, "tranche": r, "lead": -after, "kind": "recap", "suppress": []})
    return out


def date_found_notices(rows: list[dict], cfg: dict, found: dict, sent: set[str]) -> list[dict]:
    """One notice per earnings event the first time its date is known, naming the releases it
    sets (the first time Ryan can put a date on the biggest unlocks)."""
    out = []
    for key in cfg["events"]:
        ed, _timing, src = event_date(cfg, key, found)
        if ed is None:
            continue
        nkey = f"event:{key}:{ed.isoformat()}"
        if nkey in sent:
            continue
        hits = [r for r in rows if r.get("event") == key and r["date"] is not None]
        if hits:
            out.append({"key": nkey, "event": key, "date": ed, "source": src, "tranches": hits,
                        "kind": "event"})
    return out


def watch_notices(cfg: dict, today: date, sent: set[str]) -> list[dict]:
    """Reminders for the other supply dates (private-placement shares, the hedging window):
    3 sessions before and on the day, most recent due point only."""
    out = []
    for w in cfg.get("watch_dates", []):
        x = roll_forward(d(w["date"]))
        if today > x:
            continue
        to_go = sessions_between(today, x)
        due = [L for L in (3, 0) if to_go <= L]
        if not due:
            continue
        L = min(due)
        key = f"{w['id']}:L{L}"
        if key not in sent:
            out.append({"key": key, "watch": w, "date": x, "to_go": to_go, "kind": "watch",
                        "suppress": [f"{w['id']}:L3"] if L == 0 else []})
    return out


# ------------------------------------------------------------------ SEC filings

def classify_filing(form: str, items: str = "") -> str | None:
    """'supply' = an offering or a resale registration (new shares can reach the market outside
    the lock-up table, or an early release is being papered); 'sale_notice' = Form 144 (an
    affiliate intends to sell); 'earnings' = 8-K Item 2.02; 'info' = other 8-K, S-8, 13D/13G.
    Form 3/4/5 return None (reported in the summary only, never pushed on their own)."""
    f = (form or "").upper().strip()
    if f in SUPPLY_FORMS:
        return "supply"
    if f in SALE_NOTICE_FORMS:
        return "sale_notice"
    if f.startswith("8-K") and "2.02" in (items or ""):
        return "earnings"
    if f in INFO_FORMS:
        return "info"
    return None


def earnings_from_filings(filings: list[dict], cfg: dict) -> dict:
    """{event: {'date','timing','source':'sec'}} from 8-K Item 2.02 filings. The first one inside an
    event's window is taken as that event's release. Timing from the SEC acceptance time (ET):
    at or after 16:00 -> 'amc', before 9:30 -> 'bmo', otherwise 'day' (treated like amc).
    A preliminary ('flash') release also files Item 2.02 and the lock-up ignores those, so a
    live session should confirm and set the override."""
    out: dict = {}
    for f in sorted(filings, key=lambda x: x.get("filingDate", "")):
        if classify_filing(f.get("form", ""), f.get("items", "")) != "earnings":
            continue
        fd = f["filingDate"]
        for key, ev in cfg["events"].items():
            lo, hi = ev["window"]
            if lo <= fd <= hi and key not in out:
                out[key] = {"date": fd, "timing": acceptance_timing(f.get("acceptanceDateTime", "")),
                            "source": "sec"}
    return out


def acceptance_timing(stamp: str) -> str:
    """SEC acceptanceDateTime is Eastern time, e.g. '2027-02-25T16:05:12.000Z' (the Z is wrong; the
    clock is ET)."""
    try:
        t = datetime.fromisoformat(stamp.replace("Z", "")).time()
    except ValueError:
        return "amc"
    if t.hour >= 16:
        return "amc"
    if (t.hour, t.minute) < (9, 30):
        return "bmo"
    return "day"


# ------------------------------------------------------------------ text

def fmt_m(m: float) -> str:
    return f"{m / 1000:.2f}B" if m >= 1000 else f"{m:.0f}M"


def when_text(r: dict) -> str:
    if r["date"] is None:
        return "date not set"
    s = r["date"].strftime("%a %b %-d, %Y")
    return f"no later than {s}" if r.get("no_later_than") else s


def release_line(r: dict) -> str:
    bits = [f"{fmt_m(r['shares_m'])} shares (up to)",
            f"{r['pct_of_float'] * 100:.0f}% of the {fmt_m(r['float_before_m'])} that can trade"]
    if r.get("value_bn"):
        bits.append(f"~${r['value_bn']:.0f}B at today's price")
    if r.get("days_volume"):
        bits.append(f"~{r['days_volume']:.1f} days of average volume")
    return ", ".join(bits)
