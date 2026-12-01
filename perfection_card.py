"""Put watch card: the daily, plain instructions for the "Put watch" routine.

Ryan, live turn 2026-12-01: "Make it a routine for me to watch. I need better instructions though
make it more simple so when i see it and i know exactly what price to watch and what put option
to buy." The routine (docs/perfection-routine-prompt.md) runs after the close, fetches prices and
option quotes from Robinhood, and calls this script. All the rules are in perfection.py ("the
put"); this file only applies them and writes the card. It never places an order.

  python3 perfection_card.py symbols                       which stocks to quote
  python3 perfection_card.py breaks --quotes Q.json        which of them need a put picked today
  python3 perfection_card.py expiry --dates D1,D2,...      the expiry to use
  python3 perfection_card.py card --quotes Q.json --puts P.json --held H.json [--dry]
                                                           write perfection_card.md and the state
Files: Q.json {"WMT": 118.7, ...} (today's close); P.json {"WMT": {"expiry": "2027-02-19",
"quotes": [{strike, bid, ask, open_interest, delta, instrument_id}]}}; H.json [{"sym", "expiry",
"strike", "quantity", "avg_price", "account"}] (Ryan's open puts, any account).
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import perfection as pf

HERE = Path(__file__).resolve().parent
WATCH = HERE / "perfection_watch.json"
STATE = HERE / "perfection_card_state.json"
CARD = HERE / "perfection_card.md"
WATCH_ROWS = 8
SIGNAL_DAYS = 3          # a BUY not taken drops off the card after this many sessions
EVIDENCE = ("Tested 2012-2026 on big stocks, these exact rules LOST 27% of the money paid per put on "
            "average: about 1 in 5 made money (+125% on average), the rest lost about 69%, and only 3 of "
            "15 years came out ahead (perfection_results.md section 4). Only spend what you are fine losing.")


def money(x) -> str:
    return f"${x:,.2f}"


def nice_date(d: str) -> str:
    x = date.fromisoformat(d)
    return f"{x.strftime('%b')} {x.day} {x.year}"


def load(path: Path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def owned() -> dict[str, str]:
    """{symbol: who} for names held long by Ryan (joint) or the agent's sleeves: a put against
    them is a hedge, not this trade."""
    out = {}
    try:
        out.update({p["symbol"]: "the agent's sleeves"
                    for p in json.loads((HERE / "sleeves_state.json").read_text()).get("picks", [])})
    except (OSError, ValueError, KeyError):
        pass
    try:
        out.update({s: "you (joint)" for s in json.loads((HERE / "watchlist_joint.json").read_text())["symbols"]})
    except (OSError, ValueError, KeyError):
        pass
    return out


def uptrend_count(g: dict, today: str, close_today=None) -> int | None:
    """Closes at or above their own 50-day among the 20 sessions before the next possible
    break: the 20 before `today` when close_today is None (a break today), else the 19 before
    today plus today (a break on the next session)."""
    flags = [f for f in (g.get("above") or []) if f[0] < today]
    if close_today is None:
        win = [f[1] for f in flags[-20:]]
    else:
        win = [f[1] for f in flags[-19:]] + [close_today >= g["sma50"]]
    return sum(win) if len(win) >= 15 else None


def listed(watch: dict) -> dict:
    """PRICED / BEYOND names from the watch job."""
    return {s: g for s, g in (watch.get("names") or {}).items() if pf.rank(g.get("label")) <= 1}


def symbols(watch: dict, state: dict, held_syms=()) -> list[str]:
    return sorted(set(listed(watch)) | set(state.get("signals", {})) | set(held_syms))


def breaks(watch: dict, state: dict, quotes: dict, today: str) -> list[dict]:
    """Names that CLOSED below their line today for the first time: a put must be picked."""
    own, out = owned(), []
    for s, g in listed(watch).items():
        c = quotes.get(s)
        if s in state.get("signals", {}) or c is None:
            continue
        tail = g.get("tail") or []           # [[date, close, 50-day], ...] from the watch job
        prev = [t for t in tail if t[0] < today]
        if not prev:
            continue
        line = next((t[2] for t in tail if t[0] == today), g.get("sma50"))
        if not pf.fresh_break(prev[-1][1], prev[-1][2], c, line, g.get("sma200"), uptrend_count(g, today)):
            continue
        out.append({"sym": s, "close": c, "line": round(line, 2), "target_strike": pf.target_strike(line),
                    "owned": s in own})
    return out


def sessions_between(a: str, b: str) -> int:
    d, n = date.fromisoformat(a), 0
    end = date.fromisoformat(b)
    while d < end:
        d += timedelta(days=1)
        n += d.weekday() < 5
    return n


def build(watch: dict, state: dict, quotes: dict, puts: dict, held: list[dict], today: str,
          weekday: int) -> tuple[str, dict, bool, str]:
    """Returns (card markdown, new state, notify?, title)."""
    names, own = watch.get("names") or {}, owned()
    sig = dict(state.get("signals", {}))
    buys, skipped, sells = [], [], []

    # 1. new signals
    for b in breaks(watch, state, quotes, today):
        s, g = b["sym"], names[b["sym"]]
        if b["owned"]:
            skipped.append(f"{s} closed {money(b['close'])}, below its line {money(b['line'])}, but "
                           f"{own[s]} hold it long: no put (that would be a hedge, not this trade).")
            continue
        p = puts.get(s) or {}
        pick = pf.pick_put(p.get("quotes") or [], b["target_strike"]) if p.get("expiry") else \
            {"error": "no expiry 60-110 days out"}
        lv = pf.put_levels(b["line"], g["sma200"], g["levels"]["invalidation"], p.get("expiry") or today)
        sig[s] = {"date": today, "close": b["close"], "line": b["line"], "expiry": p.get("expiry"),
                  "put": pick, "levels": lv, "label": g.get("label")}
        buys.append(s)

    # 2. open signals and Ryan's puts against their sell rules
    held_by = {}
    for h in held:
        held_by.setdefault(h["sym"], []).append(h)
    your_lines = []
    for s, hs in sorted(held_by.items()):
        lv = (sig.get(s) or {}).get("levels")
        g = names.get(s)
        for h in hs:
            levels = lv or (pf.put_levels(g["sma50"], g["sma200"], g["levels"]["invalidation"], h["expiry"])
                            if g else None)
            c = quotes.get(s)
            what = f"{s} {nice_date(h['expiry'])} ${float(h['strike']):g} put x{float(h['quantity']):g}"
            if not levels or c is None:
                your_lines.append(f"- {what}: " + ("not on the watch list, no sell rules from here." if not levels
                                                    else "no price today; check it yourself."))
                continue
            v = pf.put_check(c, levels, today)
            rule = (f"sell if {s} closes above {money(levels['stop'])}, closes at or below "
                    f"{money(levels['target'])}, or on {nice_date(levels['sell_by'])}")
            if v == "hold":
                your_lines.append(f"- {what}: HOLD ({s} closed {money(c)}). {rule[0].upper() + rule[1:]}.")
            else:
                reason = {"stop": f"{s} closed {money(c)}, above {money(levels['stop'])}: the bet is wrong",
                          "target": f"{s} closed {money(c)}, at or below the target {money(levels['target'])}",
                          "time": f"it is {nice_date(today)}, the sell-by date"}[v]
                your_lines.append(f"- **SELL {what}** tomorrow after 9:45 am ET: {reason}.")
                key = f"{s}|{h['expiry']}|{h['strike']}|{v}"
                if key not in state.get("pushed_sells", {}):
                    sells.append(key)

    # 3. expire signals: exit hit, or a BUY not taken within SIGNAL_DAYS
    for s in list(sig):
        if s in buys:
            continue
        v = pf.put_check(quotes.get(s), sig[s]["levels"], today)
        if v != "hold" or (s not in held_by and sessions_between(sig[s]["date"], today) >= SIGNAL_DAYS):
            sig.pop(s)

    # 4. the card
    weekly = weekday == 0 and state.get("last_weekly") != today
    first = not state
    notify = bool(buys or sells or weekly or first)
    parts = [f"BUY {', '.join(buys)} put" if buys else "", "SELL " + ", ".join(sorted({k.split('|')[0] for k in sells}))
             + " put" if sells else ""]
    head = "; ".join(p for p in parts if p) or ("weekly watch list" if weekly or first else "nothing to do")
    when = date.fromisoformat(today)
    title = f"Put watch {when.strftime('%a %b')} {when.day}: {head}"
    L = [f"# {title}", ""]
    if buys:
        L += ["## Buy tomorrow, after 9:45 am ET (not at the open)", ""]
        for s in buys:
            x = sig[s]
            L.append(f"**{s}** closed {money(x['close'])}, below its line {money(x['line'])}.")
            p = x["put"]
            if "error" in p:
                why = ("its options are too thin to trade fairly (spread over 10% of the price or under 100 "
                       "contracts open)" if "no liquid put" in p["error"] else p["error"])
                L.append(f"- No put to buy: {why}. Skip it.")
            else:
                L.append(f"- Buy: **{s} {nice_date(x['expiry'])} ${p['strike']:g} put**. Limit about "
                         f"{money(p['mid'])} (bid {money(p['bid'])} / ask {money(p['ask'])}). "
                         f"1 contract = ${p['cost']:,}, the most it can lose.")
            lv = x["levels"]
            L += ["- Sell it on the FIRST of:",
                  f"  - {s} closes above {money(lv['stop'])} (wrong: get out)",
                  f"  - {s} closes at or below {money(lv['target'])} (target: take the gain)",
                  f"  - {nice_date(lv['sell_by'])} (time is up)", ""]
            ern = (watch.get("earnings") or {}).get(s)
            if ern and ern <= (x.get("expiry") or ern):
                L += [f"- Earnings {nice_date(ern)} fall inside the put's life: the put loses value after the "
                      "report even if the stock does not move.", ""]
    for line in skipped:
        L += [f"- {line}", ""]
    open_sig = [s for s in sig if s not in buys and s not in held_by]
    if open_sig:
        L += ["## Earlier buy signals you have not taken", ""]
        for s in sorted(open_sig):
            x, p = sig[s], sig[s]["put"]
            put = "no liquid put" if "error" in p else f"{nice_date(x['expiry'])} ${p['strike']:g} put"
            L.append(f"- {s} (signal {nice_date(x['date'])}): {put}; still valid while {s} stays under "
                     f"{money(x['levels']['stop'])}. Drops off after {SIGNAL_DAYS} sessions.")
        L.append("")
    if your_lines:
        L += ["## Your puts", ""] + your_lines + [""]
    watch_rows, yours = [], []
    for s, g in listed(watch).items():
        c = quotes.get(s) or g.get("price")
        if s in sig or not c or c < g["sma50"] or c < g["sma200"]:
            continue
        if (uptrend_count(g, today, c) or 0) < pf.MIN_ABOVE50:
            continue                         # a close below the line would not count as a signal
        if s in own:
            yours.append(f"{s} ({own[s]})")
            continue
        watch_rows.append(((1 - g["sma50"] / c) * 100, s, c, g))
    watch_rows.sort()
    if watch_rows:
        L += ["## Watch: buy only after a CLOSE below the line", "",
              "| Stock | Close | Line (50-day) | Drop to the line | Put if it breaks (if liquid) |", "|---|---|---|---|---|"]
        for drop, s, c, g in watch_rows[:WATCH_ROWS]:
            L.append(f"| {s} | {money(c)} | {money(g['sma50'])} | {drop:.1f}% | "
                     f"strike near ${pf.target_strike(g['sma50']):,.0f}, ~90 days out |")
        L.append("")
    if yours:
        L += [f"Also priced for perfection but already held long: {', '.join(sorted(yours))}. No put on "
              "these (it would only hedge the shares). A close below the line is a reason to re-check them.", ""]
    L += [EVIDENCE, ""]
    new_state = {"signals": sig,
                 "pushed_sells": {**{k: v for k, v in state.get("pushed_sells", {}).items()
                                     if sessions_between(v, today) < 30}, **{k: today for k in sells}},
                 "last_weekly": today if weekly else state.get("last_weekly"),
                 "last_card": today if notify else state.get("last_card")}
    return "\n".join(L), new_state, notify, title


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["symbols", "breaks", "expiry", "card"])
    ap.add_argument("--quotes")
    ap.add_argument("--puts")
    ap.add_argument("--held")
    ap.add_argument("--dates", default="")
    ap.add_argument("--today", default=datetime.now(timezone.utc).astimezone(
        __import__("zoneinfo").ZoneInfo("America/New_York")).date().isoformat())
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    watch, state = load(WATCH, {}), load(STATE, {})
    if not watch.get("names"):
        sys.exit("perfection_watch.json has no graded names yet; nothing to do")
    if a.cmd == "symbols":
        held = load(Path(a.held), []) if a.held else []
        print(json.dumps(symbols(watch, state, [h["sym"] for h in held])))
    elif a.cmd == "breaks":
        print(json.dumps(breaks(watch, state, load(Path(a.quotes), {}), a.today), indent=1))
    elif a.cmd == "expiry":
        print(pf.pick_expiry([d.strip() for d in a.dates.split(",") if d.strip()], a.today) or "NONE")
    else:
        card, new, notify, title = build(watch, state, load(Path(a.quotes), {}),
                                         load(Path(a.puts), {}) if a.puts else {},
                                         load(Path(a.held), []) if a.held else [], a.today,
                                         date.fromisoformat(a.today).weekday())
        print(card)
        print("NOTIFY", "yes" if notify else "no", "|", title)
        if not a.dry:
            STATE.write_text(json.dumps(new, indent=1) + "\n")
            if notify:
                CARD.write_text(card + "\n")


if __name__ == "__main__":
    main()
