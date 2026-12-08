"""Regular-session clock for live quotes (set 2026-12-08).

From 2026-12-06 Nasdaq and NYSE Arca run an overnight session, 9 pm to 4 am ET on Sunday to
Thursday nights. The regular session, the official open and the official close did not change.
Every job in this repo decides on regular-session prices and official closes, so a live quote
time-stamped outside the regular session is not used.

Why it is needed: GitHub's cron fallbacks land 5 to 8 hours late here, inside the new overnight
window. The bottom watch, LETF signal and stock report merge FMP's live quote into the daily
bars by its timestamp, so an overnight print after midnight ET would become a bar for a trading
day that has not opened, and one before midnight would replace the official close. Measured on
the first nights (bottom-watch runs 2026-12-08 02:53Z to 07:54Z): FMP's quote still carried the
4:00 pm close, so nothing went wrong. This keeps it that way if FMP starts carrying overnight
trades.
"""
from __future__ import annotations

from datetime import datetime, time
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
OPEN = time(9, 30)
LAST = time(16, 20)   # the 4:00 pm close plus the VIX's 4:15 pm close and late prints


def in_regular_session(ts) -> bool:
    """True when a quote time (unix seconds or an aware datetime) falls on a weekday between
    9:30 am and 4:20 pm ET. Holidays are not checked: a holiday's quote carries the prior close."""
    t = datetime.fromtimestamp(float(ts), ET) if isinstance(ts, (int, float, str)) else ts.astimezone(ET)
    return t.weekday() < 5 and OPEN <= t.time() <= LAST
