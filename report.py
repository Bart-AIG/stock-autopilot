"""
Twice-daily combined strategy report (read-only, NO trading).

Runs TWO strategies off ONE history pull per name:
  1. 12-1 cross-sectional momentum (multi-week / monthly trend)  -> ranking
  2. Connors-style RSI(2) mean-reversion swing (days to ~2 weeks) -> entry setups

Writes a readable markdown report + json to logs/, headed ACTION or NO ACTION.

Modes:
  morning  : full scan. Fetch daily history (1 call/name), cache it, write report.
  intraday : reuse the morning cache, refresh LIVE prices (FMP quote) for a
             shortlist, recompute the swing trigger on the live price, write report.

IMPORTANT caveats (read these):
  - FMP free 'light' data is daily CLOSE only (no high/low), possibly unadjusted.
    "ATR" is approximated by close-to-close volatility (sigma). Stops/targets are
    estimates, not broker orders.
  - Daily indicators only change after the close. That's why the intraday run
    overlays a LIVE price as a provisional bar - so it can catch dips that develop
    during the day. Names FMP can't quote on the free tier keep their morning value.
  - This job CANNOT see your Robinhood positions live and CANNOT trade. It flags
    MARKET setups (entries) and reads a committed ledger (holdings.json, maintained
    by the trading session) to flag EXITS on the names you hold. ALL execution and
    the actual sell happen in-session, with your per-order approval.
"""

from __future__ import annotations

import argparse
import json
import statistics
from collections import Counter
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timezone, timedelta
from pathlib import Path

# Reuse the universe + helpers from the momentum tool (single source of truth).
from analyze import (
    AI_COMPLEX, BASE, LOGS, MIN_PRICE, SPECULATIVE, UNIVERSE,
    analyze as momentum_analyze,
    compute_rsi, fmp_earnings_calendar, fmp_history, load_api_key, theme_of,
)
import grade as quality
import valuation
import watchlists
import disruption
import setups as chart_setups
from session_clock import in_regular_session

CACHE = LOGS / "history_cache.json"

# Connors swing thresholds.
RSI2_OVERSOLD = 10.0     # buy trigger
STOP_SIGMA_MULT = 2.5    # stop distance = 2.5 * daily sigma (ATR proxy)


def fmp_quote_price(sym: str, key: str) -> float | None:
    """Live last price for the intraday overlay. None on paywall/empty, and None for a quote
    stamped outside the regular session (overnight or pre-market: session_clock.py), so the
    report then works from the daily closes alone."""
    url = f"{BASE}/quote?symbol={sym}&apikey={key}"
    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            d = json.loads(resp.read().decode("utf-8"))
        if isinstance(d, list) and d and d[0].get("price"):
            ts = d[0].get("timestamp")
            if ts and not in_regular_session(ts):
                return None
            return float(d[0]["price"])
    except (urllib.error.HTTPError, urllib.error.URLError, ValueError):
        return None
    return None


def connors_swing(sym: str, closes_desc: list[float], live_price: float | None = None) -> dict | None:
    """Connors RSI(2) mean-reversion setup. closes_desc is newest-first daily closes."""
    closes = ([live_price] + closes_desc) if live_price else list(closes_desc)
    if len(closes) < 201:
        return None
    price = closes[0]

    ma5 = sum(closes[:5]) / 5
    ma20 = sum(closes[:20]) / 20
    ma50 = sum(closes[:50]) / 50
    ma200 = sum(closes[:200]) / 200
    ma200_prev = sum(closes[20:220]) / 200 if len(closes) >= 220 else ma200
    rsi2 = compute_rsi(list(reversed(closes[:25])), period=2)

    rets = [closes[i] / closes[i + 1] - 1 for i in range(20) if closes[i + 1]]
    sigma = statistics.pstdev(rets) if len(rets) > 1 else 0.0

    uptrend = price > ma200 and ma200 >= ma200_prev   # only mean-revert uptrends
    oversold = rsi2 is not None and rsi2 < RSI2_OVERSOLD
    pullback = price < ma20                            # buying a dip, not a breakout
    # MIN_PRICE gates new ENTRIES only — a held name dropping under $5 must keep
    # producing indicators so the exit engine can still see it.
    is_setup = bool(uptrend and oversold and pullback and price >= MIN_PRICE)

    stop_dist = STOP_SIGMA_MULT * sigma
    stop = round(price * (1 - stop_dist), 2)
    # Revert toward the mean: 1.5R, but capped at the 20-day high — a mean-reversion
    # bounce rarely clears the recent range, and uncapped 1.5R targets on high-sigma
    # names (30%+ away) were never going to be hit before the RSI2/MA5 exits fire.
    hi20 = max(closes[:20])
    target = round(max(ma20, min(price * (1 + 1.5 * stop_dist), hi20)), 2)

    return {
        "symbol": sym,
        "price": round(price, 2),
        "rsi2": rsi2,
        "ma5": round(ma5, 2),
        "ma20": round(ma20, 2),
        "ma50": round(ma50, 2),
        "ma200": round(ma200, 2),
        "uptrend": uptrend,
        "is_setup": is_setup,
        "entry": round(price, 2),
        "stop": stop,
        "target": target,
        "stop_pct": -round(stop_dist * 100, 1),
        "sigma_pct": round(sigma * 100, 1),
    }


HOLDINGS = Path(__file__).resolve().parent / "holdings.json"
JOINT_WATCH = Path(__file__).resolve().parent / "watchlist_joint.json"

# Exit thresholds (mirror the entry rules).
RSI2_OVERBOUGHT = 70.0        # swing take-profit: bounce done (mirror of the <10 entry)
SWING_TIME_STOP_DAYS = 14     # ~10 trading days held without a target -> recycle capital.
                              # LIVE since 2026-09-02. It was defined here and read by
                              # NOTHING for the life of the file: the book therefore had
                              # no mechanical way to close a losing swing (HARD RULE 5
                              # forbids price stops), and stalled names ran to the monthly
                              # cull. Wired into evaluate_portfolio() as the third exit.
TIME_STOP_WARN_DAYS = 3       # within this many days of the time stop, an underwater RSI2
                              # bounce is annotated as the likely better exit price


def _exit_gate_phrase(days_held, graded: bool = False):
    """Name the exit gate that will ACTUALLY close a held position, per sleeve.

    Both hold branches used to end "cull/hold to monthly rebalance" unconditionally.
    That was true before 2026-09-02 and has been WRONG for a swing ever since: the
    monthly cull stopped being a swing's exit gate the moment SWING_TIME_STOP_DAYS was
    wired in, and the ~14-day time stop always fires first. It is the one Ryan-facing
    line that says what happens next, so it was pointing at the wrong mechanism on a
    date-certain sell — live case 2026-09-08, when all four swings read "cull at
    monthly rebalance" with LLY two sessions from a mechanical liquidation.

    Only `days_held` is passed because evaluate_portfolio() sets it for a SWING with a
    parseable entry_date and leaves it None otherwise — so it doubles as the sleeve
    test, and momentum (judged on the monthly re-rank, correctly NOT time-stopped)
    keeps the monthly wording. Callers reach here only when no sell fired, so
    days_held < SWING_TIME_STOP_DAYS and the countdown cannot print negative.
    """
    if graded:
        # Since 2026-09-25 the grade exit governs every scorable name, swing or momentum.
        return (f"the GRADE EXIT (sold if its quality rank leaves the top "
                f"{quality.HOLD_PCT:.0%})")
    if days_held is None:
        return "monthly rebalance"
    return (f"the TIME STOP in {SWING_TIME_STOP_DAYS - days_held}d "
            f"(held {days_held}d/{SWING_TIME_STOP_DAYS}d) — recycled then, green or red")


TRAIL_PCT = 0.15              # trailing-stop distance below the high; a winner is "green
                              # enough" to trail once price >= entry/(1-TRAIL_PCT) (~+17.6%),
                              # so a 15%-below-high stop clears breakeven (set 2026-06-17)
EARNINGS_BLACKOUT_DAYS = 14   # a swing setup reporting earnings within this many days is
                              # flagged: the 1-3 week hold would straddle the print and the
                              # suggested stop cannot protect an overnight gap. Flagged, NOT
                              # dropped — the setup stays visible so the session can judge it.
THESIS_CHECK_TTL_DAYS = 30    # how long a recorded INTACT thesis verdict silences a repeat
                              # REVIEW/THESIS-CHECK on the SAME reasons (~monthly rebalance,
                              # which is that position's real exit gate). See below.


def load_holdings() -> list[dict]:
    """Read the committed positions ledger that the trading session maintains
    (a buy appends, a sell removes). Each position: symbol, sleeve
    (swing|momentum — no 'legacy'; every position is judged each run), entry_date,
    entry_price, shares, stop, target.
    Missing/empty file -> no portfolio review (report still flags entries)."""
    if not HOLDINGS.exists():
        return []
    try:
        blob = json.loads(HOLDINGS.read_text(encoding="utf-8"))
        return blob.get("positions", []) if isinstance(blob, dict) else []
    except (ValueError, AttributeError):
        return []


def load_recent_exits(today) -> dict[str, str]:
    """Symbols closed out of the EQUITY book within the last SWING_TIME_STOP_DAYS,
    mapped to the exit date. Used to annotate the RSI(2) setup table.

    Why this exists (found 2026-09-08): a sell REMOVES the position from
    `positions`, so the "HELD" marker — which is derived from open positions only —
    drops the moment a name is exited, and the same name can re-present on the next
    run as a clean, unannotated BUY candidate. `_closed_positions` was read by
    NOTHING, so the report had no way to say "you sold this on Thursday."

    The exposure is NOT symmetric across the three exits, which is the point:
      • A TAKE-PROFIT is self-immunizing — it fires at RSI2 >= RSI2_OVERBOUGHT, the
        opposite end of the oscillator from the RSI2 < 10 entry screen, so a name
        sold that way cannot appear on the setup table on the way out.
      • A TIME STOP has no such immunity. It is indexed on ELAPSED TIME, which is
        uncorrelated with RSI2, so a time-stopped name can exit at any RSI2 —
        including deeply oversold, i.e. straight back onto this table.
    Only one time stop had fired when this was written (PNC, 2026-09-03) and it
    happened to exit un-oversold, so the loop had never actually been observed.
    That was luck, not structure.

    This ANNOTATES; it does not gate. Re-entering a name can be perfectly correct,
    and inventing a cooldown here would be the report granting itself a trading rule
    it was never given. It only ensures the run SEES the exit before deciding.

    Window is SWING_TIME_STOP_DAYS rather than a new constant: a name exited inside
    one full swing-holding period is a re-entry decision, not a fresh idea.
    """
    if not HOLDINGS.exists():
        return {}
    try:
        blob = json.loads(HOLDINGS.read_text(encoding="utf-8"))
        closed = blob.get("_closed_positions", []) if isinstance(blob, dict) else []
    except (ValueError, AttributeError):
        return {}
    out: dict[str, str] = {}
    for pos in closed:
        # Options-sleeve closes are a different book — a closed contract on an
        # underlying says nothing about re-entering the STOCK.
        if (pos.get("sleeve") or "momentum") == "options":
            continue
        sym, stamp = pos.get("symbol"), pos.get("closed_utc")
        if not sym or not isinstance(stamp, str):
            continue
        try:
            day = date.fromisoformat(stamp[:10])
        except ValueError:
            continue  # unparseable -> fail OPEN (no annotation), never a phantom one
        if 0 <= (today - day).days <= SWING_TIME_STOP_DAYS:
            # Keep the most recent exit if a name was traded more than once.
            if sym not in out or day > date.fromisoformat(out[sym]):
                out[sym] = day.isoformat()
    return out


def load_joint_watch() -> list[str]:
    """WATCH-ONLY list of the JOINT (long-term) account's holdings — kept SEPARATE
    from holdings.json on purpose. The agent can't trade the joint account, so these
    names get COVERAGE (added to the scan) and BUY/ACCUMULATE signals only; they NEVER
    drive the Agentic exit alerts (SELL/TRAIL/THESIS-CHECK) or the ntfy ACTION trigger.
    Missing/empty file -> no joint coverage (the rest of the report is unaffected)."""
    if not JOINT_WATCH.exists():
        return []
    try:
        blob = json.loads(JOINT_WATCH.read_text(encoding="utf-8"))
        return [s for s in blob.get("symbols", []) if s] if isinstance(blob, dict) else []
    except (ValueError, AttributeError):
        return []


def scan_universe() -> list[str]:
    """UNIVERSE plus any AGENTIC-held symbols (so the exit engine always has data for
    every ledger position — a held name that isn't scanned can never fire its exit
    rules) plus the JOINT watch-list names (coverage for the long-term buy screen)."""
    held = {p.get("symbol") for p in load_holdings()}
    joint = set(load_joint_watch())
    themes = set(watchlists.theme_symbols())   # Ryan's theme watchlists (2026-10-13)
    return UNIVERSE + sorted(s for s in (held | joint | themes) if s and s not in UNIVERSE)


def thesis_confirmation(pos: dict, review_keys: set, today) -> tuple[bool, str]:
    """Has this position's thesis already been researched and confirmed INTACT for the
    exact reasons flagged this run, recently enough to skip re-alerting?

    A session that answers a THESIS CHECK records the verdict on the position:

        "thesis_checked": {
          "date": "2026-08-10",              # UTC date of the research
          "verdict": "intact",               # only "intact" suppresses; anything else re-fires
          "covers": ["below_200ma", "out_of_decile"],
          "note": "$2.8B new AI contracts, ~85% of the >$4B run-rate target under contract"
        }

    Returns (suppress, note). Suppression requires ALL of: verdict == "intact", the
    verdict is <= THESIS_CHECK_TTL_DAYS old, and every reason flagged THIS run is one the
    verdict already covers. A newly-appearing reason re-fires the full check, so the
    suppression can only ever silence a repeat of the SAME question, never new evidence."""
    tc = pos.get("thesis_checked")
    if not isinstance(tc, dict) or str(tc.get("verdict", "")).lower() != "intact":
        return False, ""
    try:
        checked = datetime.strptime(tc["date"], "%Y-%m-%d").date()
    except (KeyError, TypeError, ValueError):
        return False, ""  # unparseable date -> fail OPEN and re-alert, never silently hide
    age = (today - checked).days
    if age < 0 or age > THESIS_CHECK_TTL_DAYS:
        return False, ""
    covers = set(tc.get("covers") or ())
    new_reasons = review_keys - covers
    if new_reasons:
        return False, ""  # something changed since the research — ask the question again
    expires = checked + timedelta(days=THESIS_CHECK_TTL_DAYS)
    note = (f"thesis confirmed INTACT {tc['date']} ({age}d ago) on these same reasons — "
            f"re-checks {expires:%Y-%m-%d} or sooner if a NEW reason appears")
    if tc.get("note"):
        note += f"; {tc['note']}"
    return True, note


def evaluate_portfolio(holdings: list[dict], swing_by_sym: dict, momentum_rank: dict,
                       n_decile: int, today=None,
                       grades: dict | None = None) -> tuple[list[dict], list[str]]:
    """Evaluate EVERY held position and assign a per-name action. No position is parked
    in a 'legacy' bucket — the whole book is judged on each run (BUY/SELL/HOLD style),
    treating the account as an income / grow-the-balance portfolio. Returns (rows, no_data).

    Policy (set 2026-06-17; TIME STOP added 2026-09-02):
      • SELL / TAKE-PROFIT: a name reached its target, or a swing bounce printed
        RSI2>=70 (mean-reversion done). Bank the gain.
      • SELL / TIME STOP: a SWING held >= SWING_TIME_STOP_DAYS that has neither hit its
        target nor printed its bounce. Fires green OR red — it is the book's only
        mechanical loss discipline, since HARD RULE 5 forbids price stops. Both price
        exits above are functions of the recent price range and so collapse toward the
        entry (measured: the RSI2>=70 trigger sits a mean 0.84% from entry across the
        book); elapsed time cannot, which is why this is the mechanism that closes
        losers. Momentum positions are exempt — they are judged on the monthly re-rank.
      • TRAIL: a winner that has run far enough that a stop 15% below its high clears
        breakeven gets a ratchet-UP trailing stop = max(entry, 0.85*price). Up only — a
        winner can then only ever be sold for a locked-in gain. (Current price proxies the
        running high; the session ratchets the broker stop only when this would raise it.)
      • MONITOR-TRAIL: green enough to trail, but the position is under one share, and a
        fractional position cannot carry a broker stop of any kind — the native trail is
        not placeable, so HARD RULE 5 makes it "monitored, not automatic". Surfaced as its
        own action so the alert never instructs Ryan to set a stop the app won't offer.
      • REVIEW / THESIS-CHECK: below the 200-day MA, or a momentum name out of the top
        decile — a possible thesis break. Research the news; sell only if the thesis is
        dead, otherwise hold to the monthly rebalance.
      • HOLD: in profit but still building a cushion toward a trailing stop; or underwater
        with an intact thesis — NO price stop (thesis-managed, culled at monthly rebalance).

    A REVIEW/THESIS-CHECK already answered "intact" is not re-asked for
    THESIS_CHECK_TTL_DAYS — see thesis_confirmation().

    GRADE EXIT (2026-09-25, replaces the time stop): a held name whose quality rank
    falls out of the top quality.HOLD_PCT (25%) is SOLD, green or red. The grade is
    what justified owning it; when it is gone, so is the reason. The 14-day TIME STOP
    now fires ONLY as a fail-safe for a held name the grade could not score (no/short
    history) — it no longer recycles a leader that is simply basing."""
    today = today or datetime.now(timezone.utc).date()
    grades = grades or {}
    rows, no_data = [], []
    for pos in holdings:
        sym = pos.get("symbol")
        sleeve = pos.get("sleeve") or "momentum"
        # Options-sleeve entries (single-leg contracts logged by the options autopilot)
        # are NOT equity positions — the routine manages their exits on its own cadence.
        # Judging their UNDERLYING here fires phantom thesis-checks (e.g. a bearish PUT's
        # underlying being below its 200MA is the thesis WORKING, not a break).
        if sleeve == "options":
            continue
        # Sleeve-process positions (routine prompt v16) exit only on sleeves.py's rules,
        # decided near the close. Judging them here would fire take-profit / grade-exit
        # lines the sleeves do not use. LEVX positions (levx.py) exit on their own clock.
        if sleeve in ("swing_q", "swing_m", "levx"):
            continue
        s = swing_by_sym.get(sym)
        if not s:
            no_data.append(sym)
            continue
        price = s["price"]
        entry, target, stop = pos.get("entry_price"), pos.get("target"), pos.get("stop")
        native = pos.get("native_trail_pct")  # native (in-app) trailing stop, % trail
        ma200, rsi2 = s.get("ma200"), s.get("rsi2")
        rank = momentum_rank.get(sym)
        pnl = (price - entry) / entry if entry else None

        sell_reasons, review, review_keys = [], [], set()
        underwater = pnl is not None and pnl < 0

        # TIME STOP — the exit that is NOT indexed on the recent price range.
        # Measured 2026-09-02: the RSI2>=70 take-profit trigger sits within a mean 0.84%
        # of the entry price across the whole book, because a 2-period RSI traverses
        # oversold->overbought inside the same few sessions' range the entry was taken
        # from. Both price-based exits therefore collapse toward the entry, and NEITHER
        # closes a loser: under HARD RULE 5 a swing carries no price stop, so a stalled
        # position ran until the monthly cull. This constant was defined at module level
        # and read by nothing — the author's intended loss discipline was never wired up.
        # Elapsed time cannot collapse onto the entry price, which is exactly why it is
        # the right third mechanism: a swing that has neither hit its target nor printed
        # its bounce inside the window had its chance and did not pay. Recycle the capital.
        # SWING ONLY — a momentum position is a multi-week trend hold judged on the
        # monthly re-rank, and time-stopping it would defeat its whole premise.
        g = grades.get(sym)
        days_held, time_stop, grade_exit = None, False, False
        if g and not g["keep"]:
            grade_exit = True
            sell_reasons.append(
                f"GRADE EXIT — quality {g['score']}/{quality.N_TRAITS}, rank {g['rank']}/{g['n']} "
                f"(top {g['pct']:.0%}) fell out of the top {quality.HOLD_PCT:.0%}: the reason to own "
                f"it is gone ({format(pnl, '+.1%') if pnl is not None else 'P/L unknown'})")
        if sleeve == "swing" and pos.get("entry_date"):
            try:
                entered = datetime.strptime(str(pos["entry_date"]), "%Y-%m-%d").date()
                days_held = (today - entered).days
            except (TypeError, ValueError):
                days_held = None  # unparseable -> fail OPEN (no time stop), never a phantom sell
            # Fail-safe only: the grade exit governs every name it can score.
            if days_held is not None and days_held >= SWING_TIME_STOP_DAYS and not g:
                time_stop = True
                # Wording deliberately does NOT claim "no bounce printed": the branch
                # tests elapsed time ONLY, and the one way a bounced name survives to
                # get here is the underwater RSI2 print, which is an OPTIONAL exit and
                # is routinely declined (PNC, the first name this fires on, printed
                # RSI2 71.6 the day before its time stop). Asserting an untested
                # condition in the alert Ryan reads would be wrong exactly when it
                # matters most.
                # pnl is None whenever entry_price is missing/zero (see its assignment
                # above), and the time stop is the ONE exit that fires without consulting
                # it — elapsed time is the trigger, so an unknown P/L is no reason to skip
                # a mechanical exit. Format defensively rather than gating the branch: an
                # unguarded {pnl:+.1%} here raises TypeError and takes the WHOLE report
                # down, which under the playbook bars every autonomous equity trade. Same
                # idiom the HOLD branch below already uses.
                sell_reasons.append(
                    f"TIME STOP — held {days_held}d (>= {SWING_TIME_STOP_DAYS}d) and still "
                    f"open: the mean-reversion window has passed with no exit taken "
                    f"({format(pnl, '+.1%') if pnl is not None else 'P/L unknown — no entry_price'})"
                    f" — recycle the capital")

        if target and price >= target:
            sell_reasons.append(f"hit target {target} — take profit")
        if sleeve == "swing" and rsi2 is not None and rsi2 >= RSI2_OVERBOUGHT:
            if underwater:
                # An RSI2 bounce on a position still below basis is NOT a profit take —
                # calling it one has repeatedly misled the alert reader (IREN 7/20, INOD
                # 7/21). Surface it honestly as an optional exit-into-strength.
                # When the time stop is CLOSE, say so on this line: a position that will
                # be recycled within days anyway is better sold INTO a bounce than out of
                # one, so the clock is the decisive fact for the reader — not the print.
                # `not time_stop` is load-bearing, not defensive: without it the window
                # is one-sided and stays TRUE forever once crossed, so a position PAST
                # the stop printed "NOTE: -1d to the time stop" — a negative countdown
                # advising a better exit price on a name being SOLD in the same alert.
                # Found 2026-09-02 by exercising the function against the live book;
                # the merge's own edge cases (13d/14d/green-at-20d) all missed it
                # because none combined underwater + bounce + past-stop, which is
                # exactly what PNC, the first name to fire, is.
                soon = (not time_stop and not g and days_held is not None
                        and 0 <= SWING_TIME_STOP_DAYS - days_held <= TIME_STOP_WARN_DAYS)
                sell_reasons.append(
                    f"RSI2 {rsi2} overbought but position UNDERWATER ({pnl:+.0%}) — "
                    f"optional exit-into-strength; policy default is hold-on-thesis"
                    + (f". NOTE: {SWING_TIME_STOP_DAYS - days_held}d to the time stop "
                       f"(held {days_held}d) — this bounce is likely the better exit price"
                       if soon else ""))
            else:
                sell_reasons.append(f"RSI2 {rsi2} overbought — swing bounce done, take profit")
        if ma200 and price < ma200:
            review.append(f"below 200-day MA ({ma200}) — possible trend/thesis break")
            review_keys.add("below_200ma")
        if sleeve == "momentum" and rank and rank > n_decile:
            review.append(f"out of top decile (rank {rank}/{n_decile}) — rotate candidate")
            review_keys.add("out_of_decile")

        # A recorded INTACT thesis verdict silences a REPEAT thesis-check on the SAME
        # reasons for THESIS_CHECK_TTL_DAYS. Without this, a name that is simply below its
        # 200-day MA re-fires REVIEW/THESIS-CHECK on EVERY run forever — IREN was researched
        # and confirmed intact on 2026-08-10 and alerted again on 2026-08-11 with no new
        # information, which is exactly the "same issue every session" pattern CLAUDE.md's
        # standing principle says to fix at the root. Suppression is deliberately narrow:
        # it never hides NEW information — a reason the verdict didn't cover, an expired
        # verdict, a non-"intact" verdict, or any SELL reason all re-fire the full check.
        confirmed, thesis_note = thesis_confirmation(pos, review_keys, today)

        # "Green enough" to trail: the name has run far enough that a TRAIL_PCT-below-high
        # stop clears breakeven (price >= entry / (1-TRAIL_PCT) ≈ +17.6% for 15%). The
        # suggested stop floors at breakeven so a winner can only ever be sold for a gain.
        green_enough = bool(entry and price >= entry / (1 - TRAIL_PCT))
        suggested = round(max(entry, price * (1 - TRAIL_PCT)), 2) if green_enough else None

        # A sub-1-share position CANNOT carry a broker stop of any kind, native trailing
        # included — HARD RULE 5 already says so ("Fractional / sub-1-share positions
        # can't carry a broker stop → monitored, not automatic"), but this function did
        # not implement it: it fired the same "set a 15% native trailing stop in-app"
        # instruction on every green-enough name regardless of size. On a fractional
        # position that instruction is unactionable — Ryan opens the app and there is no
        # stop to set — so the winner-protection mechanism silently does not exist. Route
        # these to an honest MONITOR action instead of a TRAIL one. (Live case: the LLY
        # 0.420254sh entry of 2026-08-27 would have fired an impossible TRAIL alert at
        # $1,399.71. Names above ~$1,000/share are structurally fractional at this account
        # size once the ~15-20% per-name cap is applied.)
        shares = pos.get("shares")
        fractional = shares is not None and 0 < shares < 1

        if sell_reasons:
            # A TIME STOP is never "optional" and is never a "take-profit" — it is the
            # book's only mechanical loss discipline, so it outranks both other labels
            # and fires whether the position is green or red.
            if grade_exit:
                action = "SELL / GRADE EXIT"
            elif time_stop:
                action = "SELL / TIME STOP (stalled)"
            elif underwater:
                action = "EXIT-INTO-STRENGTH (underwater — optional)"
            else:
                action = "SELL / TAKE-PROFIT"
            note = sell_reasons + review
        elif native:
            action = "HOLD"
            note = [f"native {native}% trailing stop set in-app — auto-locks the gain "
                    f"({pnl:+.0%})"] + review
        elif review and confirmed:
            # Same reasons, already researched and answered "intact" — report the state
            # without re-raising it as an action. Deliberately NOT a "REVIEW" action, so it
            # drops out of review_signals and off the ntfy THESIS CHECK line.
            action = "HOLD (thesis confirmed)"
            note = [thesis_note] + review
        elif review:
            action = "REVIEW / THESIS-CHECK"
            note = review + ["sell only if the thesis is dead; else hold to "
                             + _exit_gate_phrase(days_held, g is not None)]
        elif green_enough and fractional:
            action = "MONITOR-TRAIL (fractional — native stop not placeable)"
            note = [f"winner {pnl:+.0%} — GREEN ENOUGH, but the position is {shares:g} sh "
                    f"(<1). A fractional position cannot carry a broker stop, so the "
                    f"{TRAIL_PCT:.0%} native trail is NOT placeable in-app: per HARD RULE 5 "
                    f"this one is MONITORED, not automatic. Discretionary decision at the "
                    f"~{suggested} floor — bank it manually, or round the position up to a "
                    f"whole share first so a native trail becomes possible."] + review
        elif green_enough:
            action = f"TRAIL: set {TRAIL_PCT:.0%} native trailing stop in-app"
            note = [f"winner {pnl:+.0%} — GREEN ENOUGH: Ryan sets a {TRAIL_PCT:.0%} NATIVE "
                    f"trailing stop in-app (locks ≥{suggested}). The agent places no stop."] + review
        elif pnl is not None and pnl < 0:
            action = "HOLD (thesis-watch)"
            note = [f"underwater {pnl:+.0%}; no price stop — sell only if the thesis breaks, "
                    f"else " + _exit_gate_phrase(days_held, g is not None)]
        else:
            action = "HOLD"
            note = [f"{('up '+format(pnl, '+.0%')) if pnl is not None else 'flat'}; "
                    f"building toward the +{(1 / (1 - TRAIL_PCT) - 1):.0%} trailing-stop trigger"]

        rows.append({"symbol": sym, "sleeve": sleeve, "price": price, "entry": entry,
                     "pnl": pnl, "stop": stop, "new_stop": suggested, "native": native,
                     "shares": shares, "fractional": fractional,
                     "days_held": days_held, "time_stop_days": SWING_TIME_STOP_DAYS,
                     "grade": g.get("grade") if g else None,
                     "quality": g.get("score") if g else None,
                     "quality_rank": g.get("rank") if g else None,
                     "action": action, "note": "; ".join(note)})
    return rows, no_data



# Long-term accumulation (joint port) thresholds. The PRIMARY signal is TECHNICAL —
# a confirmed long-term uptrend (price > rising 200-day MA + positive 12-1 momentum)
# currently OVERSOLD / pulled back on the technicals (RSI + moving averages). The
# valuation grade (valuation.py) is the second read: cheap vs its own history, by how much.
LT_RSI_VALUE = 45.0      # RSI14 <= this = pulled back enough to be an accumulation entry
LT_MA50_BAND = 1.01      # price at/under 50-day MA * this = "on sale" within the uptrend
LT_RSI_OVERSOLD = 35.0   # RSI14 <= this (or RSI2 < 10) = genuinely oversold, not just a mild dip


def technical_grade(rsi14, rsi2) -> str:
    """Primary TECHNICAL read for the joint screen: how oversold the pullback is."""
    deep = (rsi14 is not None and rsi14 <= LT_RSI_OVERSOLD) or (rsi2 is not None and rsi2 < 10)
    return "🟢 oversold" if deep else "🟡 dip"


def long_term_accumulation(momentum: list[dict], swing_by_sym: dict,
                           joint_held: set, agentic_held: set) -> list[dict]:
    """Buy/accumulate screen for the long-term (joint) port: OVERSOLD WITHIN AN UPTREND.

    Gate (durable growth trend): price above a RISING 200-day MA AND positive 12-1
    momentum — a high-growth name whose long-term trend is intact (not a falling knife).
    PRIMARY signal (TECHNICAL): the name is pulled back / oversold — price at/below the
    50-day MA, OR RSI14 in a value zone (<=45). Candidates are RANKED by how oversold they
    are (RSI + distance below the moving averages), so the most washed-out dips surface first.

    The technicals identify the oversold entry; the valuation grade (valuation.py, vs the
    name's own 10-yr multiples, industry-aware) is attached later and breaks ties."""
    rows = []
    for r in momentum:  # momentum rows carry mom_12_1, rsi14, ma50/ma200, above_ma200, close
        sym = r["symbol"]
        mom, rsi14 = r.get("mom_12_1_pct"), r.get("rsi14")
        ma50, price, above200 = r.get("ma50"), r.get("close"), r.get("above_ma200")
        s = swing_by_sym.get(sym)
        rising200 = s["uptrend"] if s else bool(above200)  # price>ma200 AND ma200 rising
        ma20, rsi2 = (s.get("ma20"), s.get("rsi2")) if s else (None, None)
        # Durable long-term uptrend in a growth name (positive 12-1 momentum).
        if not (above200 and rising200 and mom is not None and mom > 0):
            continue
        # Oversold / pulled back on the technicals — not extended.
        disc20 = round((price / ma20 - 1) * 100, 1) if ma20 else None
        disc50 = round((price / ma50 - 1) * 100, 1) if ma50 else None
        on_sale = (ma50 and price <= ma50 * LT_MA50_BAND) or (rsi14 is not None and rsi14 <= LT_RSI_VALUE)
        if not on_sale:
            continue
        rows.append({"symbol": sym, "theme": theme_of(sym), "price": price,
                     "mom_12_1_pct": mom, "rsi14": rsi14, "rsi2": rsi2,
                     "disc_ma20_pct": disc20, "disc_ma50_pct": disc50,
                     "signal": technical_grade(rsi14, rsi2),
                     "held_joint": sym in joint_held, "held_agentic": sym in agentic_held})
    # PRIMARY ranking is TECHNICAL: most oversold first (lowest RSI14), deepest pullback
    # below the 50-day MA breaks ties. Momentum/fundamentals are context, not the sort key.
    rows.sort(key=lambda x: (x["rsi14"] if x["rsi14"] is not None else 999,
                             x["disc_ma50_pct"] if x["disc_ma50_pct"] is not None else 0))
    return rows


VALUE_FETCH_CAP = 40   # bound the per-run valuation fetches for joint candidates


def _sleeve_picks() -> list[str]:
    """This month's SWING_M picks from sleeves_state.json (built each morning)."""
    try:
        st = json.loads((Path(__file__).resolve().parent / "sleeves_state.json").read_text(encoding="utf-8"))
        return [p["symbol"] for p in st.get("picks", []) if p.get("symbol")]
    except (OSError, ValueError, AttributeError, KeyError, TypeError):
        return []


def _quality_watch_symbols() -> list[str]:
    """Names on the Quality @ 200-day list, so its routine finds them valued."""
    try:
        return json.loads((Path(__file__).resolve().parent / "quality_watch_state.json")
                          .read_text(encoding="utf-8")).get("candidates", [])
    except (OSError, ValueError, AttributeError):
        return []


VALUE_TOP_GRADES = 25   # the quality-ranking table's rows also get a valuation column


def build_value_data(momentum: list[dict], swings: list[dict], key: str,
                     grades: dict | None = None, mode: str = "morning") -> dict:
    """Valuation grade (valuation.py) for the names the report shows it on:
    joint accumulation candidates, the top of the quality ranking (morning), and the
    Quality @ 200-day watch list (morning). Rows valued earlier today are reused from
    valuation.json, so intraday runs only fetch new joint candidates. Saves the cache.
    Returns {sym: valuation dict}; a name FMP can't value is simply absent."""
    swing_by_sym = {s["symbol"]: s for s in swings}
    joint_held = set(load_joint_watch())
    agentic_held = {p.get("symbol") for p in load_holdings()}
    cands = long_term_accumulation(momentum, swing_by_sym, joint_held, agentic_held)
    syms = [r["symbol"] for r in cands[:VALUE_FETCH_CAP]]
    if mode == "morning":
        top = sorted((grades or {}).items(), key=lambda kv: kv[1]["rank"])[:VALUE_TOP_GRADES]
        # Every joint holding too: its forward target (valuation.forward_target) is the
        # fundamental leg of the joint price-target alerts (price_targets.py, 2026-10-09).
        syms += [s for s, _ in top] + _quality_watch_symbols() + _sleeve_picks() + sorted(joint_held)
        syms += watchlists.theme_symbols()
    now = datetime.now(timezone.utc)
    cache = valuation.load_cache()
    rows = valuation.build(syms, key, cache=cache, today=now.strftime("%Y-%m-%d"))
    try:
        valuation.save_cache({**cache, **rows}, now.strftime("%Y-%m-%dT%H:%MZ"))
    except OSError:
        pass
    return rows


def _load_fresh_cache(key: str) -> dict:
    """Return today's cached histories, rebuilding via a full scan if missing/stale."""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if CACHE.exists():
        try:
            blob = json.loads(CACHE.read_text(encoding="utf-8"))
            if blob.get("date") == today and blob.get("histories"):
                return blob["histories"]
        except (ValueError, AttributeError):
            pass
    print("  no fresh morning cache - rebuilding with a full scan...")
    _, _, cache = _scan_full_list(key, scan_universe())
    CACHE.write_text(json.dumps({"date": today, "histories": cache}), encoding="utf-8")
    return cache


def scan_intraday(key: str, _unused: list[str]) -> tuple[list[dict], list[dict]]:
    """Afternoon: reuse cached history (or rebuild). Refresh LIVE prices for the
    names nearest a swing trigger (uptrend + RSI2<25) AND every held position —
    exits (stop breaches especially) must be judged on live prices, not the
    morning cache. Starter plan (300 calls/min) absorbs the quote calls easily."""
    cache = _load_fresh_cache(key)
    momentum, base = [], {}
    for sym in scan_universe():
        rows = cache.get(sym)
        if not rows:
            continue
        m = momentum_analyze(sym, rows)
        if m:
            momentum.append(m)
        closes_desc = [r["price"] for r in rows if "price" in r]
        s = connors_swing(sym, closes_desc)
        if s:
            base[sym] = (rows, s)

    held_syms = {p.get("symbol") for p in load_holdings()}
    # Names already in an uptrend and near oversold can flip to an entry trigger
    # intraday; held names always get a live price so exit rules see reality.
    near = {sym for sym, (_, s) in base.items()
            if sym in held_syms
            or (s["uptrend"] and s["rsi2"] is not None and s["rsi2"] < 25)}

    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    swings = []
    for sym, (rows, s) in base.items():
        if sym in near:
            live = fmp_quote_price(sym, key)
            time.sleep(0.2)
            if live:
                # Drop today's partial EOD row (if FMP already lists one) so the
                # live overlay doesn't count today twice.
                closes_hist = [r["price"] for r in rows
                               if "price" in r and r.get("date") != today_str]
                s2 = connors_swing(sym, closes_hist, live_price=live)
                if s2:
                    s2["live_overlay"] = True
                    swings.append(s2)
                    continue
        swings.append(s)
    return momentum, swings


def pick_options_candidates(momentum: list[dict], max_each: int = 5,
                            grades: dict | None = None) -> dict:
    """From the momentum ranking, pick options-worthy UNDERLYINGS (not contracts).

      CALLS (bullish): strongest uptrends — above the 200-day MA and not already
            extended (RSI14 < 75), taken in momentum-rank order.
      PUTS  (bearish): clear downtrends — below the 200-day MA with weak momentum and
            RSI14 in ~25-55 (rolling over, not already washed out), weakest first.

    These are candidates for the options sleeve (single-leg long calls/puts). This is
    PURELY TECHNICAL and runs in CI with no broker access — the session still picks the
    actual contract off the live chain (~30-45 DTE, ~0.35 delta, IV-sane, liquid) and
    gates each with the news/thesis check. See docs/options-strategy.md."""
    calls, puts = [], []
    if grades:
        # 2026-09-25: the grade drives the options book too. Calls only on A-grade
        # leaders not already extended; puts only on the bottom 10% below the 200-day.
        rsi14 = {r["symbol"]: r.get("rsi14") for r in momentum}
        for sym, g in sorted(grades.items(), key=lambda kv: kv[1]["rank"]):
            rsi = rsi14.get(sym)
            if g["eligible"] and rsi is not None and rsi < 75 and len(calls) < max_each:
                calls.append({"symbol": sym, "mom_12_1_pct": g["mom_12_1_pct"], "rsi14": rsi,
                              "grade": g["grade"], "spec": sym in SPECULATIVE})
        for sym, g in sorted(grades.items(), key=lambda kv: kv[1]["rank"], reverse=True):
            rsi = rsi14.get(sym)
            if (g["pct"] >= 0.90 and g["price"] < g["sma200"] and rsi is not None
                    and 25 <= rsi < 55 and len(puts) < max_each):
                puts.append({"symbol": sym, "mom_12_1_pct": g["mom_12_1_pct"], "rsi14": rsi,
                             "grade": g["grade"], "spec": sym in SPECULATIVE})
        return {"calls": calls, "puts": puts}
    for r in momentum:  # already sorted by momentum desc → strongest first
        rsi = r.get("rsi14")
        if r.get("above_ma200") and rsi is not None and rsi < 75 and len(calls) < max_each:
            calls.append({"symbol": r["symbol"], "mom_12_1_pct": r.get("mom_12_1_pct"),
                          "rsi14": rsi, "spec": r["symbol"] in SPECULATIVE})
    for r in sorted(momentum, key=lambda x: x.get("mom_12_1_pct") or 0):  # weakest first
        rsi = r.get("rsi14")
        if r.get("above_ma200") is False and rsi is not None and 25 <= rsi < 55 \
                and len(puts) < max_each:
            puts.append({"symbol": r["symbol"], "mom_12_1_pct": r.get("mom_12_1_pct"),
                         "rsi14": rsi, "spec": r["symbol"] in SPECULATIVE})
    return {"calls": calls, "puts": puts}


def _first_trading_day_of_month(d):
    """First weekday (Mon-Fri) of d's month. Approximates the first trading day —
    it ignores market holidays, which is fine for a reminder nudge (worst case the
    reminder lands a day early when Jan 1 / July 4 etc. fall on the first weekday)."""
    first = d.replace(day=1)
    while first.weekday() >= 5:  # Sat=5, Sun=6
        first += timedelta(days=1)
    return first


def write_report(momentum: list[dict], swings: list[dict], mode: str,
                 value_data: dict | None = None,
                 earnings_cal: dict | None = None,
                 grades: dict | None = None) -> Path:
    value_data = value_data or {}
    grades = grades or {}
    # {SYMBOL: 'YYYY-MM-DD'} of upcoming reports; {} means UNKNOWN, not "none coming".
    earnings_cal = earnings_cal or {}
    momentum.sort(key=lambda r: r["mom_12_1_pct"], reverse=True)
    n_decile = max(1, int(len(momentum) * 0.10))
    # ENTRIES (2026-09-25): the quality GRADE picks WHICH names may be bought (top 10%,
    # >= 9/12 traits, beating SPY over 3 months); the pullback trigger picks WHEN (RSI2
    # dip or a 21-EMA pullback). An RSI(2) dip on a non-leader is no longer a setup —
    # it is listed as excluded so the reader can see what the grade filtered out.
    setups, excluded_dips = [], []
    for s in swings:
        g = grades.get(s["symbol"])
        if g:
            s["grade"], s["quality"] = g["grade"], g["score"]
            s["quality_rank"], s["quality_n"] = g["rank"], g["n"]
        if s["price"] < MIN_PRICE:
            continue
        trig = quality.pullback_trigger(g, s["price"], s["rsi2"]) if g and g["eligible"] else None
        if trig:
            s["trigger"] = trig
            s["is_setup"] = True
            setups.append(s)
        else:
            if s["is_setup"]:
                excluded_dips.append(s)   # the old RSI2 screen would have bought this
            s["is_setup"] = False
    setups.sort(key=lambda s: s.get("quality_rank") or 9999)
    excluded_dips.sort(key=lambda s: (s["rsi2"] if s["rsi2"] is not None else 99))
    now = datetime.now(timezone.utc)
    stamp = now.strftime("%Y-%m-%d_%H%M")

    # DATA-INTEGRITY GUARD: a real day ALWAYS ranks the universe (~200 names). Zero
    # resolved names means the data fetch FAILED (blocked host / network allowlist /
    # bad-or-missing FMP_API_KEY / outage) - NOT a quiet no-trade day. Scream, don't whisper.
    if len(momentum) == 0:
        msg = (f"# Strategy report - {mode.upper()}  ({now.strftime('%Y-%m-%d %H:%M UTC')})\n\n"
               "## >>> DATA ERROR <<<\n\n"
               "Zero names resolved - the data fetch FAILED. Likely causes: the host "
               "financialmodelingprep.com is not in this environment's network allowlist, "
               "a missing/invalid FMP_API_KEY, or an FMP outage.\n\n"
               "**This is NOT a no-trade day. The report is INVALID. Do NOT propose or place "
               "any trades off it.**\n")
        md_path = LOGS / f"report_{stamp}_{mode}.md"
        md_path.write_text(msg, encoding="utf-8")
        (LOGS / f"report_{stamp}_{mode}.json").write_text(json.dumps(
            {"mode": mode, "generated_utc": now.isoformat(), "action": "DATA ERROR",
             "error": "zero names resolved - data fetch failed"}, indent=2), encoding="utf-8")
        print("!!! DATA ERROR: 0 names resolved - data fetch failed. Report INVALID.")
        return md_path

    # --- Portfolio review: judge EVERY held position, assign a per-name action ---
    swing_by_sym = {s["symbol"]: s for s in swings}
    momentum_rank = {r["symbol"]: i for i, r in enumerate(momentum, 1)}
    holdings = load_holdings()
    port, port_no_data = evaluate_portfolio(holdings, swing_by_sym, momentum_rank, n_decile,
                                            grades=grades)
    grade_exits = [r for r in port if r["action"].startswith("SELL / GRADE EXIT")]
    # A time stop is a SELL but not a take-profit — it gets its own alert line so a
    # session pasting the notification is never told to "take profit" on a stalled
    # position it is closing for the opposite reason.
    time_stops = [r for r in port if r["action"].startswith("SELL / TIME STOP")]
    sells = [r for r in port if r["action"].startswith("SELL / TAKE-PROFIT")]
    trailing = [r for r in port if r["action"].startswith("TRAIL")]
    # Green-enough winners too small to carry a native trail — a real action for Ryan
    # (bank manually / round up to a whole share), just not the "set a 15% trail" one.
    monitor_trails = [r for r in port if r["action"].startswith("MONITOR-TRAIL")]
    # Underwater RSI2 bounces are surfaced on the THESIS CHECK line (hold is the policy
    # default), NOT the TAKE PROFIT / SELL line — labeling them "take profit" repeatedly
    # misled the alert (IREN 2026-07-20, INOD 2026-07-21).
    reviews = [r for r in port
               if r["action"].startswith("REVIEW") or r["action"].startswith("EXIT-INTO-STRENGTH")]
    # HELD markers / rotation reflect EQUITY positions only — an options-sleeve contract
    # on an underlying is not a stock holding (a new equity buy would not be an "add").
    held_syms = {p.get("symbol") for p in holdings if (p.get("sleeve") or "momentum") != "options"}
    # Names exited from the equity book inside the last swing-holding period. The HELD
    # marker vanishes on a sell, so without this a name sold this week re-presents as a
    # clean setup — see load_recent_exits().
    recent_exits = load_recent_exits(now.date())
    rotation = ([r["symbol"] for r in momentum[:n_decile] if r["symbol"] not in held_syms][:8]
                if (sells or time_stops or grade_exits or reviews) else [])

    # Joint long-term port — buy/accumulate signals only (watch-only; never an exit
    # alert and never part of the ACTION trigger, which stays driven by the Agentic book).
    joint_held = set(load_joint_watch())
    lt_rows = long_term_accumulation(momentum, swing_by_sym, joint_held, held_syms)
    dis_notes = disruption.load_notes()
    for r in lt_rows:  # attach the valuation + disruption grades when available
        r["value"] = value_data.get(r["symbol"], {})
        r["disruption"] = disruption.for_row(r["value"], dis_notes, now.date())
    # Rank: oversold before dip (the technical signal stays primary), then names NOT
    # threatened by disruption, then cheaper vs its own history (LOW-confidence valuation
    # grades rank as N/A), then the most oversold RSI14.
    lt_rows.sort(key=lambda x: (0 if x["signal"].startswith("🟢") else 1,
                                1 if disruption.threatened(x["disruption"]) else 0,
                                valuation.rank_tier(x["value"]),
                                x["rsi14"] if x["rsi14"] is not None else 999))

    action = ("ACTION" if (setups or sells or time_stops or grade_exits or trailing or monitor_trails)
              else "NO ACTION (swing); momentum is informational")

    lines = []
    lines.append(f"# Strategy report - {mode.upper()}  ({now.strftime('%Y-%m-%d %H:%M UTC')})")
    lines.append(f"\n## >>> {action} <<<\n")

    # Monthly rebalance ritual — fires on the first trading day of the month so the
    # alert itself reminds the session to run the periodic portfolio review (swing +
    # options stay daily/rule-driven; only momentum/concentration/laggard-cull are calendar-based).
    today = now.date()
    if today == _first_trading_day_of_month(today):
        lines.append("## 📅 MONTHLY REBALANCE DUE (first trading day of the month)")
        lines.append("Run the monthly portfolio review alongside today's signals:")
        lines.append("- **Momentum rotate:** re-rank the 12-1 top decile (below); exit held momentum "
                     "names that dropped out of the decile or broke the 200-day MA; weigh the better-play list.")
        lines.append("- **Concentration check:** trim any position over the per-name cap (30% of account "
                     "value) or the speculative sleeve over ~25%; confirm the operational reserve.")
        lines.append("- **Cull the laggards:** this is the moment to sell underwater names whose thesis "
                     "has weakened — they carry no price stop, so the monthly review is their exit gate.")
        if today.month in (1, 4, 7, 10):
            lines.append("- **Quarterly deep review:** re-confirm the thesis on every long-held position "
                         "and re-sleeve (swing/momentum) anything that has drifted.")
        lines.append("")

    # Portfolio review first — managing what we hold (take profit / trail / hold) takes
    # priority over new entries. EVERY position is judged each run; nothing is parked.
    lines.append("## Portfolio review — every position (take-profit / trail / hold)")
    if port:
        lines.append("Each holding is judged on every run. Confirm with a live quote and approve any "
                     "action in-session.\n")
        lines.append("| Ticker | Sleeve | Grade | Price | Entry | P/L | Action | Why |")
        lines.append("|---|---|---|---|---|---|---|---|")
        for r in port:
            pnl = f"{r['pnl']:+.0%}" if r["pnl"] is not None else "—"
            entry = r["entry"] if r["entry"] is not None else "—"
            gr = (f"{r['grade']} {r['quality']}/{quality.N_TRAITS} #{r['quality_rank']}"
                  if r.get("grade") else "—")
            lines.append(f"| {r['symbol']} | {r['sleeve']} | {gr} | {r['price']} | {entry} | {pnl} | "
                         f"{r['action']} | {r['note']} |")
        if rotation:
            lines.append(f"\n- 🔄 **Better-play rotation:** top-decile momentum names you don't hold — "
                         f"{', '.join(rotation)}. Fund a new entry by exiting a weak name above.")
    else:
        lines.append("_No holdings ledger yet. The trading session writes `holdings.json` on each fill "
                     "(buy → add, sell → remove); once populated, every position is judged here._")
    if port_no_data:
        lines.append(f"\n_No price data this run for held: {', '.join(s for s in port_no_data if s)} — not evaluated._")
    lines.append("")

    if not grades:
        lines.append("## ⚠️ QUALITY GRADE UNAVAILABLE — no entries this run")
        lines.append("The grade could not be computed (missing history / SPY). Entries require a "
                     "grade, so NO BUY signals are issued. Exits still run (time-stop fail-safe).\n")
    lines.append("## Leader pullback setups — quality grade picks WHAT, the pullback picks WHEN")
    if setups:
        # Earnings gate. A missing date leaves the row unflagged exactly as before this
        # gate existed — absence of data is never read as absence of earnings.
        blackout = str(now.date() + timedelta(days=EARNINGS_BLACKOUT_DAYS))
        for s in setups:
            s["theme"] = theme_of(s["symbol"])
            s["speculative"] = s["symbol"] in SPECULATIVE
            s["held"] = s["symbol"] in held_syms
            # Only meaningful when NOT currently held: a name we still own is already
            # marked HELD, and an add is a different decision from a re-entry.
            s["recent_exit"] = None if s["held"] else recent_exits.get(s["symbol"])
            s["earnings_date"] = earnings_cal.get(s["symbol"])
            s["earnings_soon"] = bool(s["earnings_date"] and s["earnings_date"] <= blackout)
        lines.append(f"Top {quality.ELIGIBLE_PCT:.0%} of the universe by quality grade "
                     f"(>= {quality.MIN_ELIGIBLE_SCORE}/{quality.N_TRAITS} traits, beating SPY over 3 months), "
                     "pulling back: RSI2<10 or a touch of the 21-day EMA. Entry/stop/target are ESTIMATES.\n")
        lines.append("| Ticker | Grade | Q | Rank | Trigger | Theme | Spec | Held | Earnings | Price | RSI2 | Entry | Stop | Target | Stop% |")
        lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for s in setups:
            spec = "SPEC" if s["speculative"] else ""
            held = "HELD" if s["held"] else (f"EXITED {s['recent_exit']}" if s["recent_exit"] else "")
            wide = " ⚠" if abs(s["stop_pct"]) > 15 else ""
            ern = (f"⚠️ {s['earnings_date']}" if s["earnings_soon"]
                   else (s["earnings_date"] or ""))
            lines.append(f"| {s['symbol']} | {s.get('grade')} | {s.get('quality')}/{quality.N_TRAITS} | "
                         f"#{s.get('quality_rank')} | {s.get('trigger')} | "
                         f"{s['theme']} | {spec} | {held} | {ern} | {s['price']} | {s['rsi2']} | "
                         f"{s['entry']} | {s['stop']} | {s['target']} | {s['stop_pct']}%{wide} |")

        # --- Concentration / correlation / sizing analysis ---
        themes = Counter(s["theme"] for s in setups)
        total = len(setups)
        ai_n = sum(n for th, n in themes.items() if th in AI_COMPLEX)
        spec_n = sum(1 for s in setups if s["speculative"])
        wide_n = sum(1 for s in setups if abs(s["stop_pct"]) > 15)
        # "Other" is the fallback for unmapped tickers, not a real theme — never
        # call it a correlated cluster.
        clusters = Counter({th: n for th, n in themes.items() if th != "Other"})
        lines.append("\n### How to read this (concentration & sizing)")
        ern_soon = [s for s in setups if s["earnings_soon"]]
        if ern_soon:
            lines.append("- ⚠️ **Reports earnings inside the hold window:** "
                         + ", ".join(f"{s['symbol']} ({s['earnings_date']})" for s in ern_soon)
                         + f". A 1-3 week swing straddles the print, and the suggested stop "
                           f"cannot protect an overnight gap — a name can beat and still gap down "
                           f"(TPR beat EPS on 2026-08-13 and fell 16% the same day). Treat these as "
                           f"NO-ENTRY unless the earnings move IS the thesis.")
        held_overlap = [s["symbol"] for s in setups if s["held"]]
        if held_overlap:
            lines.append(f"- 📌 **Already held (marked HELD):** {', '.join(held_overlap)}. A new buy "
                         "ADDS to the existing position — skip unless you mean to add, and re-check "
                         "the per-name cap on the combined size.")
        exit_overlap = [(s["symbol"], s["recent_exit"]) for s in setups if s.get("recent_exit")]
        if exit_overlap:
            lines.append(
                "- 🔁 **Recently EXITED (re-entry, not a fresh idea):** "
                + ", ".join(f"{sym} on {day}" for sym, day in exit_overlap)
                + f". Sold from this book inside the last {SWING_TIME_STOP_DAYS}d, so the HELD marker "
                  "is gone but the history is not. A TIME STOP exit is the live case — it fires on "
                  "elapsed time, which is uncorrelated with RSI2, so a stalled name can be sold and "
                  "re-screen as oversold the same day. Buying it back restarts the clock on the trade "
                  "the time stop just ended. This is a FLAG, not a ban — say why the re-entry is "
                  "different from the hold that just failed.")
        if ai_n >= max(3, total * 0.5):
            lines.append(f"- 🔴 **Correlated cluster:** {ai_n}/{total} setups are in the AI/tech complex "
                         "(semis, AI-infra, quantum, photonics). They move together — buying several is "
                         "**ONE leveraged AI bet, not diversification.** Pick 1-2, not the cluster.")
        elif clusters and clusters.most_common(1)[0][1] >= 3:
            top_theme, top_cnt = clusters.most_common(1)[0]
            lines.append(f"- 🟡 **Cluster:** {top_cnt}/{total} setups are '{top_theme}' — correlated, don't buy them all.")
        if spec_n:
            lines.append(f"- ⚠️ **{spec_n}/{total} are speculative** (high-vol). Size tiny; keep TOTAL speculative "
                         "exposure ≤ ~20-25% of the account.")
        if wide_n:
            lines.append(f"- ⚠️ **{wide_n} have stops wider than 15%** (marked ⚠) — extreme volatility. Size so the "
                         "dollar-risk-to-stop is small, not the dollar position.")
        lines.append("- ✅ **Discipline:** take the highest-ranked, least-correlated names. Per-name cap "
                     "30% of account value; target 3-4 concurrent positions, minimum entry ~$600. Equity "
                     "capital excludes the 20% options bucket and the 5% reserve. The agent places NO stop "
                     f"(HARD RULE 5): exits are the RSI2>={RSI2_OVERBOUGHT:.0f} take-profit on a green "
                     f"position, the GRADE EXIT (rank leaves the top {quality.HOLD_PCT:.0%}), and Ryan's "
                     "native trail once green enough.")
    else:
        lines.append("No leader pullbacks today (no top-graded name is pulling back). Hold / wait — a "
                     "'no-trade' day is normal and correct.")
    if excluded_dips:
        lines.append("\n**Excluded — RSI2 dips on names that are NOT leaders** (the old screen would have "
                     "bought these; the grade filters them out): "
                     + ", ".join(f"{s['symbol']} ({s.get('grade', '?')} {s.get('quality', '?')}/{quality.N_TRAITS})"
                                 for s in excluded_dips[:15]))

    # --- Quality ranking (the grade) ---
    if grades:
        top = sorted(grades.items(), key=lambda kv: kv[1]["rank"])[:25]
        lines.append(f"\n## Quality ranking — top 25 of {len(grades)} (A = buyable, B = holdable)")
        lines.append("Value = valuation grade vs the name's own 10-yr multiples; Disruption = is the business "
                     "being disrupted or doing the disrupting (legends under the joint section). Display "
                     "only: neither changes the grade.\n")
        lines.append("| # | Ticker | Grade | Q | RS vs SPY 3M | Off 52W hi | Value | Disruption | Traits firing |")
        lines.append("|---|---|---|---|---|---|---|---|---|")
        _notes = disruption.load_notes()
        for sym, g in top:
            rs = f"{g['rs_3m_pct']:+.1f}%" if g['rs_3m_pct'] is not None else "—"
            lines.append(f"| {g['rank']} | {sym} | {g['grade']} | {g['score']}/{quality.N_TRAITS} | "
                         f"{rs} | {g['off_high_pct']}% | {valuation.short(value_data.get(sym))} | "
                         f"{disruption.cell(disruption.for_row(value_data.get(sym), _notes, now.date()))} | "
                         f"{quality.trait_string(g)} |")

    lines.append(f"\n## 12-1 momentum ranking (top decile = {n_decile} of {len(momentum)})")
    lines.append("Multi-week / monthly trend holds. Rebalance on a monthly cadence, not daily.\n")
    lines.append("| # | Ticker | mom12-1% | RSI14 | >200MA |")
    lines.append("|---|---|---|---|---|")
    for rank, r in enumerate(momentum[:n_decile + 5], 1):
        flag = "**TOP**" if rank <= n_decile else ""
        lines.append(f"| {rank} {flag} | {r['symbol']} | {r['mom_12_1_pct']} | {r['rsi14']} | "
                     f"{str(r.get('above_ma200'))[0]} |")

    # --- Joint long-term port — accumulate signals (watch-only, BUY side only) ---
    lines.append("\n## Joint long-term port — accumulate signals (oversold within an uptrend)")
    lines.append("Watch-only — the agent can't trade the joint account, so this surfaces BUY/ADD "
                 "ideas ONLY (no exit alerts, not part of the ACTION trigger). **Primary signal is "
                 "TECHNICAL:** a confirmed long-term uptrend (price above a RISING 200-day MA + positive "
                 "12-1 momentum) that is **oversold / pulled back** on the technicals (RSI + moving "
                 "averages), ranked most-oversold first. **Signal:** 🟢 oversold (RSI14 ≤ 35 or RSI2 < 10) "
                 "/ 🟡 dip. **Value** = the valuation grade: how far the price sits from what the "
                 "name's own 10-year multiples imply (positive = undervalued by that much), with the "
                 "multiples chosen for its industry. Within each signal tier, cheaper names rank first.\n")
    if lt_rows:
        adds = [r for r in lt_rows if r["held_joint"]]
        ideas = [r for r in lt_rows if not r["held_joint"] and not r["held_agentic"]][:10]
        hdr = ("| Signal | Ticker | Theme | Price | RSI14 | RSI2 | vs 20d | vs 50d | mom12-1% "
               "| Value | Fair | Analysts | Disruption | Basis |")
        sep = "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
        def _fmt(x):
            return f"{x:.1f}" if isinstance(x, (int, float)) else "—"
        def _pct(x):
            return f"{x:+.1f}%" if isinstance(x, (int, float)) else "—"
        def _row(r):
            v = r.get("value") or {}
            d = r.get("disruption")
            basis = v.get("profile", "")
            if v.get("flags"):
                basis += ": " + "; ".join(v["flags"])
            if disruption.why(d):
                basis += " | disruption: " + disruption.why(d)
            if disruption.value_trap(v, d):
                basis = "**VALUE TRAP?** " + basis
            return (f"| {r['signal']} | {r['symbol']} | {r['theme']} | {r['price']} | {_fmt(r['rsi14'])} "
                    f"| {_fmt(r['rsi2'])} | {_pct(r['disc_ma20_pct'])} | {_pct(r['disc_ma50_pct'])} "
                    f"| {r['mom_12_1_pct']} | {valuation.short(v)} | {v.get('fair') or '—'} "
                    f"| {valuation.analyst_cell(v)} | {disruption.cell(d)} | {basis or '—'} |")
        if adds:
            lines.append("**Held in the joint port — ADD / average-in candidates (oversold within their uptrend):**")
            lines.append(hdr); lines.append(sep)
            lines.extend(_row(r) for r in adds)
        if ideas:
            lines.append("\n**New long-term ideas you don't hold (oversold uptrends):**")
            lines.append(hdr); lines.append(sep)
            lines.extend(_row(r) for r in ideas)
        if not adds and not ideas:
            lines.append("_Qualifying names this run are all already held in the Agentic book — nothing new for the joint port._")
        lines.append("\n_The technical screen is the SIGNAL (oversold within an uptrend); the valuation "
                     "grade says whether the price is cheap for that business, and the disruption grade says "
                     "whether the business itself is under threat. Confirm each with the "
                     "news/thesis (HARD RULE 7) before buying: a name can sit below its own history "
                     "because its future really is worse._")
        lines.append("\n" + valuation.LEGEND)
        lines.append("\n" + disruption.LEGEND)
    else:
        lines.append("_No long-term accumulation signals this run — no qualifying growth name is currently on sale. "
                     "Normal; wait for a pullback._")

    # --- Options candidates (sleeve: options) — underlyings only, acted in-session ---
    opts = pick_options_candidates(momentum, grades=grades)
    # --- SWING_M picks: grade context, DISPLAY ONLY (Ryan's choice 2026-10-02, option B).
    # The sleeves are mechanical and the standing ban forbids unattended filters, so these
    # columns never change a pick; they are here so Ryan sees what the sleeve is holding.
    sleeve_picks = _sleeve_picks()
    if sleeve_picks:
        _sn, _vc = disruption.load_notes(), valuation.load_cache()
        held_m = {p.get("symbol") for p in holdings if p.get("sleeve") == "swing_m"}
        lines.append("\n## SWING_M picks — grade context (display only, never a filter)")
        lines.append("This month's top-10 by 12-month return, traded mechanically by the sleeve. The "
                     "valuation and disruption grades are shown for context only: the tested rules have "
                     "no such filter and the standing ban forbids adding one without a live Ryan turn "
                     "(see grades_filter_results.md for the backtest of using them as a filter).\n")
        lines.append("| Ticker | Held now | Value | Disruption | Why |")
        lines.append("|---|---|---|---|---|")
        for sym in sleeve_picks:
            v = value_data.get(sym) or _vc.get(sym)
            d = disruption.for_row(v, _sn, now.date())
            lines.append(f"| {sym} | {'yes' if sym in held_m else 'no'} | {valuation.short(v)} | "
                         f"{disruption.cell(d)} | {disruption.why(d) or '—'} |")

    # --- Ryan's theme watchlists (2026-10-13): his picks, graded for context. ---
    themes = (watchlists.load_state().get("themes") or {}) if mode == "morning" else {}
    if themes:
        _sn, _vc = disruption.load_notes(), valuation.load_cache()
        lines.append("\n## Theme watchlists — your picks, graded (display only)")
        lines.append("Names on your Robinhood theme lists. Quality is grade.py's letter (A/A+ buyable, "
                     "B holdable, C neither); value and disruption as above. Context, not signals.\n")
        lines.append("| List | Ticker | Quality | Value | Disruption |")
        lines.append("|---|---|---|---|---|")
        for t in themes.values():
            for sym in t.get("symbols") or []:
                g = grades.get(sym) if grades else None
                q = f"{g['grade']} {g['score']}/{quality.N_TRAITS} #{g['rank']}" if g else "not scanned"
                v = value_data.get(sym) or _vc.get(sym)
                d = disruption.for_row(v, _sn, now.date())
                lines.append(f"| {t.get('name', '')} | {sym} | {q} | {valuation.short(v)} | {disruption.cell(d)} |")

    lines.append("\n## Options candidates (sleeve: options — single-leg LONG)")
    lines.append("Underlyings only, drawn from the quality grade: CALLS on top-graded leaders, PUTS on "
                 "bottom-graded laggards. **Options bucket = 20% of account value, no per-trade cap; paused if "
                 "the bucket loses 40%** (see CLAUDE.md HARD RULE 8). Pick the contract off the live chain "
                 "(21-45 DTE, ~0.35 delta) and grade it with options_grade.grade_contract() on current quotes; "
                 "only a combined A/A+ may enter.\n")
    if opts["calls"]:
        lines.append("**Calls (bullish — strong uptrend > 200MA):**")
        lines.append("| Ticker | mom12-1% | RSI14 | Spec |")
        lines.append("|---|---|---|---|")
        for c in opts["calls"]:
            lines.append(f"| {c['symbol']} | {c['mom_12_1_pct']} | {c['rsi14']} | "
                         f"{'SPEC' if c['spec'] else ''} |")
    if opts["puts"]:
        lines.append("\n**Puts (bearish — downtrend < 200MA):**")
        lines.append("| Ticker | mom12-1% | RSI14 | Spec |")
        lines.append("|---|---|---|---|")
        for p in opts["puts"]:
            lines.append(f"| {p['symbol']} | {p['mom_12_1_pct']} | {p['rsi14']} | "
                         f"{'SPEC' if p['spec'] else ''} |")
    if not opts["calls"] and not opts["puts"]:
        lines.append("_No clean options candidates this run._")

    lines.append("\n---")
    lines.append("_Read-only. No positions checked, no trades placed. Bring this into a session "
                 "to act with live quotes and per-order approval._")

    md_path = LOGS / f"report_{stamp}_{mode}.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")
    (LOGS / f"report_{stamp}_{mode}.json").write_text(
        json.dumps({"mode": mode, "generated_utc": now.isoformat(),
                    "action": action, "swing_setups": setups,
                    "portfolio_review": port, "sell_signals": sells,
                    "time_stop_signals": time_stops,
                    "grade_exit_signals": grade_exits,
                    "excluded_dips": [{"symbol": s["symbol"], "grade": s.get("grade"),
                                       "quality": s.get("quality"), "rsi2": s["rsi2"]}
                                      for s in excluded_dips],
                    "quality_top": [dict(symbol=k, **{kk: vv for kk, vv in v.items() if kk != "traits"})
                                    for k, v in sorted(grades.items(), key=lambda kv: kv[1]["rank"])[:25]],
                    "trail_signals": trailing,
                    "monitor_trail_signals": monitor_trails,
                    "review_signals": reviews,
                    "rotation_candidates": rotation,
                    "momentum_top": momentum[:n_decile],
                    "joint_accumulation": lt_rows,
                    "options_candidates": opts}, indent=2), encoding="utf-8")
    return md_path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["morning", "intraday"], default="morning")
    ap.add_argument("--limit", type=int, default=0, help="test: only scan first N names")
    args = ap.parse_args()

    key = load_api_key()
    LOGS.mkdir(exist_ok=True)

    # Always include held symbols so the exit engine sees every ledger position.
    universe = scan_universe()[: args.limit] if args.limit else scan_universe()

    print(f"Combined report - mode={args.mode}, {len(universe)} names")
    if args.mode == "morning":
        # temporarily scan the (possibly limited) universe
        momentum, swings, cache = _scan_full_list(key, universe)
        if not args.limit:
            today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            CACHE.write_text(json.dumps({"date": today, "histories": cache}), encoding="utf-8")
            print(f"  cached {len(cache)} histories")
        else:
            print("  (limited test, no cache)")
    else:
        shortlist = universe  # refresh live for all (intraday quote calls)
        momentum, swings = scan_intraday(key, shortlist)

    # Quality grade over the whole scanned universe (pure; no extra API calls).
    histories = cache if args.mode == "morning" else _load_fresh_cache(key)
    grades = quality.grade_universe(histories) if histories else {}
    print(f"  graded {len(grades)} names")
    eligible = {sym for sym, g in grades.items() if g["eligible"]}
    setups = [s for s in swings
              if s["symbol"] in eligible and s["price"] >= MIN_PRICE
              and quality.pullback_trigger(grades[s["symbol"]], s["price"], s["rsi2"])]
    # Valuation grade (valuation.py): industry-aware, vs each name's own 10-yr history.
    value_data = build_value_data(momentum, swings, key, grades, args.mode) if momentum else {}
    # Chart-setup score (setups.py) for the Quality @ 200-day list and the joint
    # watch-list, so the quality routine can rank its names by most bullish chart
    # (Ryan, live turn 2026-10-14). Morning only; display/ranking, never a trade gate.
    if args.mode == "morning" and not args.limit:
        build_chart_setups(histories, key)
        # Rally quality flag for SPY / QQQ (rally_check.py; Ryan, live turn 2026-11-05).
        # Read by the Joint risk watch. Advisory only, never a trade gate.
        build_rally_check(key)
    # Earnings gate for the swing setups: ONE market-wide call, only when there are
    # setups to gate. {} on any failure -> the screen degrades to earnings-blind.
    earnings_cal = (fmp_earnings_calendar(key, days=EARNINGS_BLACKOUT_DAYS + 7)
                    if setups else {})
    path = write_report(momentum, swings, args.mode, value_data, earnings_cal, grades)
    print(f"\nRanked {len(momentum)} momentum, found {len(setups)} swing setup(s).")
    print(f"Wrote {path}")
    print("NOTE: read-only. No trades placed. No Robinhood access.")


def fmp_ohlc(sym: str, key: str, days: int = 430) -> list[dict] | None:
    """Full daily bars (open/high/low/close/volume), newest first, or None. The chart
    scorer draws trendlines through highs and lows, which the light history lacks."""
    to_d = datetime.now(timezone.utc).date()
    url = (f"{BASE}/historical-price-eod/full?symbol={sym}"
           f"&from={to_d - timedelta(days=days)}&to={to_d}&apikey={key}")
    for attempt in range(2):
        try:
            with urllib.request.urlopen(url, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data if isinstance(data, list) and data else None
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt == 0:
                time.sleep(2)
                continue
            return None
        except (urllib.error.URLError, TimeoutError, ValueError):
            return None
    return None


def build_rally_check(key: str) -> None:
    """Write rally_check.json: is the SPY / QQQ rally FRAGILE (light volume + narrow)?
    Drops today's bar (a partial session understates volume). Never fails the report."""
    try:
        import rally_check
        today = datetime.now(timezone.utc).date().isoformat()
        def bars(sym):
            rows = fmp_ohlc(sym, key, days=430) or []
            return sorted((r for r in rows if r.get("date", "") < today), key=lambda r: r["date"])
        results = {s: rally_check.check(bars(s), bars(e)) for s, e in rally_check.PAIRS.items()}
        out = Path("rally_check.json")
        prior = json.loads(out.read_text()) if out.exists() else {}
        summary = rally_check.summary(results, prior)
        out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"  rally check: {summary['flag']} since {summary['since']}")
    except Exception as exc:  # noqa: BLE001 - advisory file, never block the report
        print(f"  rally check skipped: {exc}")


def _tracker_watch_symbols() -> list[str]:
    """Names on the joint tracker's watchlist that the quality list may not cover:
    the re-buy watch and the new-industry names (joint_tracker_data.json), so the
    tracker's ranking has a chart-setup score for them too."""
    out = []
    for path, key in (("rebuy_watch.json", "names"), ("joint_tracker_data.json", "new_industry")):
        try:
            with open(path) as f:
                out += list((json.load(f).get(key) or {}).keys())
        except (OSError, ValueError, AttributeError):
            pass
    return out


def build_chart_setups(histories: dict, key: str) -> None:
    """Write setups.json for the Quality @ 200-day names plus the joint watch-list,
    from full OHLC bars (falls back to the scan's close-only history for a name the
    full endpoint doesn't serve). Never fails the report."""
    try:
        syms = list(dict.fromkeys(_quality_watch_symbols() + load_joint_watch()
                                  + _tracker_watch_symbols()))
        hist, full = {}, 0
        for sym in syms:
            rows = fmp_ohlc(sym, key)
            time.sleep(0.2)
            if rows:
                full += 1
            else:
                rows = histories.get(sym) or fmp_history(sym, key)
            if rows:
                hist[sym] = rows
        blob = chart_setups.build(hist, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"))
        chart_setups.save_cache(blob)
        print(f"  chart setups scored for {len(blob['rows'])} of {len(syms)} names "
              f"({full} on full OHLC)")
    except Exception as exc:  # display-only: a failure here must not lose the report
        print(f"  chart setups skipped: {exc}")


def _scan_full_list(key: str, names: list[str]):
    momentum, swings, cache = [], [], {}
    for i, sym in enumerate(names, 1):
        rows = fmp_history(sym, key)
        if rows is None:
            continue
        cache[sym] = rows
        m = momentum_analyze(sym, rows)
        if m:
            momentum.append(m)
        closes_desc = [r["price"] for r in rows if "price" in r]
        s = connors_swing(sym, closes_desc)
        if s:
            swings.append(s)
        if i % 25 == 0:
            print(f"  {i}/{len(names)} scanned...")
        time.sleep(0.2)
    return momentum, swings, cache


if __name__ == "__main__":
    main()
