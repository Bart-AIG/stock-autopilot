#!/usr/bin/env python3
"""
pcs.py: the PCS sleeve, one SPY put credit spread a month, as formulas. Pure functions plus a
small CLI that the Trading Autopilot routine calls. This file places no order.

Authority: Ryan, live turn 2026-12-16 ("We can just do it on the agentic account"), after the
review of a premium-selling income guide (docs/options-research-2026-12-16-exits.md).
Spec: docs/pcs-sleeve.md. Tests: test_pcs.py (they check these formulas against the backtest's
own entries, strikes and exits on all 106 monthly cycles, 2017-12 to 2026-10).

THE RULES (the tested ones: options_backtest.py for entries, options_exits_test.py for exits)
  When      the decision window (15:20-15:52 ET) of the FIRST SESSION AFTER each monthly
            expiration, into the next monthly expiration (25 to 35 days out). The monthly
            expiration is the 3rd Friday, or the session before it when that Friday is a
            holiday. One cycle, one entry: a missed entry day is a missed month.
  Strikes   short = round(SPY x (1 - 0.5 x VIX/100 x sqrt(days/365))), about a 27-delta put;
            long  = short - 5. days = calendar days to expiration.
  Size      contracts = floor(W_PCS x base / max loss of one spread), max loss = (5 - credit)
            x 100. Zero means no trade this month (logged). base = 95% of sleeve money.
  Exits     checked once a session, in the decision window, on the spread's mid mark, from the
            session after entry, in this order:
              profit  mark <= 50% of the entry credit
              stop    mark >= 3x the entry credit (a loss of 2x the credit)
              time    7 or fewer calendar days to expiration
            The entry credit is the spread's MID at entry (the backtest's closes), not the fill.
  No stop orders at the broker, no rolling, no adjustment, no re-entry inside a cycle.

STANDING BAN (as for every sleeve): no unattended run adds a gate, filter, news, earnings or
VIX check, or changes a parameter. Changing a rule or the weight needs a live Ryan turn.

CLI
  python3 pcs.py plan --now <UTC ISO> --spot <SPY> --vix <VIX>
        today's role: entry day or not, the target expiration, days, strikes; and the open
        position's strikes, so the run knows which contracts to quote.
  python3 pcs.py decide <live.json> --now <UTC ISO> --sleeve-money <$>
        live.json = {"spot":..., "vix":..., "short": {"bid":..,"ask":..}, "long": {"bid":..,"ask":..}}
        (the quotes of the strikes `plan` printed). Prints the action and the limit prices.
  python3 pcs.py pnl [--short-mid X --long-mid Y]
        U (open, at mid) and R (closed, live trades only) for capital.py drawdown.
  python3 pcs.py score
        live trades, wins, P/L, and the measured crossing cost against the backtest's.
"""

from __future__ import annotations

import json
import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
STATE = HERE / "pcs_state.json"
ET = ZoneInfo("America/New_York")

W_PCS = 0.13          # share of the base. Set 2026-12-16 from SWING_Q (40 -> 33) and SWING_M (30 -> 24). Only a live Ryan turn changes it.
INVEST_FRAC = 0.95    # same 5% operational reserve as sleeves.py
WIDTH = 5             # dollars between the strikes
Z = 0.5               # short strike: about 27 delta
TP = 0.5              # take profit at 50% of the entry credit
STOP = 2.0            # stop at a loss of 2x the entry credit (mark at 3x)
DTE_EXIT = 7          # close with 7 or fewer calendar days left
ENTRY_CONCESSION = 0.02   # first try: net credit = mid - 2 cents
TOUCH_FLOOR = 0.80        # a credit at the touch below 80% of mid is not taken this run


# ----------------------------------------------------------------------------- calendar

def _default_is_session(d: date) -> bool:
    import sleeves
    return sleeves.is_session(d)


def third_friday(y: int, m: int) -> date:
    d = date(y, m, 1)
    d += timedelta((4 - d.weekday()) % 7)
    return d + timedelta(14)


def monthly_expiration(y: int, m: int, is_session=_default_is_session) -> date:
    """The 3rd Friday, or the last session before it when that Friday is a holiday."""
    d = third_friday(y, m)
    while not is_session(d):
        d -= timedelta(1)
    return d


def next_session(d: date, is_session=_default_is_session) -> date:
    d += timedelta(1)
    while not is_session(d):
        d += timedelta(1)
    return d


def _months_around(d: date, before: int, after: int):
    y, m = d.year, d.month
    for k in range(-before, after + 1):
        mm = m + k
        yield y + (mm - 1) // 12, (mm - 1) % 12 + 1


def cycle(today: date, is_session=_default_is_session) -> dict:
    """Today's role. entry_day is True on the first session after a monthly expiration."""
    exps = [monthly_expiration(y, m, is_session) for y, m in _months_around(today, 2, 3)]
    entry_day = any(next_session(e, is_session) == today for e in exps)
    target = min(e for e in exps if e > today)
    return {"today": today.isoformat(), "entry_day": entry_day, "expiration": target.isoformat(),
            "dte": (target - today).days}


# ----------------------------------------------------------------------------- formulas

def strikes(spot: float, vix: float, dte: int) -> tuple[int, int]:
    short = round(spot * (1 - Z * vix / 100 * math.sqrt(dte / 365)))
    return short, short - WIDTH


def mid(bid: float, ask: float) -> float:
    return (float(bid) + float(ask)) / 2


def contracts(sleeve_money: float, credit: float) -> int:
    """floor(W_PCS x base / max loss of one spread); credit per share."""
    max_loss = (WIDTH - credit) * 100
    if W_PCS <= 0 or max_loss <= 0:
        return 0
    return int(math.floor(W_PCS * INVEST_FRAC * sleeve_money / max_loss + 1e-9))


def exit_reason(entry_credit: float, mark: float, dte: int) -> str | None:
    """The tested exit, in the tested order. entry_credit and mark are per share (mids)."""
    if mark <= (1 - TP) * entry_credit:
        return "profit"
    if mark >= (1 + STOP) * entry_credit:
        return "stop"
    if dte <= DTE_EXIT:
        return "time"
    return None


def cents_down(x: float) -> float:
    return math.floor(round(x * 100, 6)) / 100


def cents_up(x: float) -> float:
    return math.ceil(round(x * 100, 6)) / 100


# ----------------------------------------------------------------------------- state

def read_state(path: Path = STATE) -> dict:
    return json.loads(path.read_text())


def mode(state: dict) -> str:
    """live: real orders. paused: exits only. paper: log at the quotes, place nothing."""
    st = state.get("status")
    if st == "paused":
        return "paused"
    return "live" if (W_PCS > 0 and st == "live") else "paper"


def et_date(now: str) -> date:
    t = datetime.fromisoformat(now.strip().replace("Z", "+00:00"))
    if t.tzinfo is None:
        t = t.replace(tzinfo=timezone.utc)
    return t.astimezone(ET).date()


def plan(state: dict, *, now: str, spot: float, vix: float, is_session=_default_is_session) -> dict:
    today = et_date(now)
    c = cycle(today, is_session)
    out = {"mode": mode(state), **c}
    pos = state.get("position")
    if pos:
        out["position"] = {"expiration": pos["expiration"], "short": pos["short_strike"],
                           "long": pos["long_strike"], "contracts": pos["contracts"]}
        out["quote"] = {"expiration": pos["expiration"], "short": pos["short_strike"], "long": pos["long_strike"]}
    elif c["entry_day"]:
        s, l = strikes(spot, vix, c["dte"])
        out["strikes"] = {"short": s, "long": l}
        out["quote"] = {"expiration": c["expiration"], "short": s, "long": l}
    else:
        out["quote"] = None
    return out


def decide(state: dict, live: dict, *, now: str, sleeve_money: float, is_session=_default_is_session) -> dict:
    """One decision-window pass. Returns {"action": "enter"|"exit"|"hold"|"none"|"reconcile", ...}."""
    today = et_date(now)
    c = cycle(today, is_session)
    m = mode(state)
    sb, sa = float(live["short"]["bid"]), float(live["short"]["ask"])
    lb, la = float(live["long"]["bid"]), float(live["long"]["ask"])
    spread_mid = mid(sb, sa) - mid(lb, la)
    touch_credit = sb - la             # sell the short at its bid, buy the long at its ask
    touch_debit = sa - lb              # buy the short back at its ask, sell the long at its bid
    base = {"mode": m, "today": c["today"], "spread_mid": round(spread_mid, 4),
            "model_cost": round(model_cost(mid(sb, sa), mid(lb, la)), 4)}
    pos = state.get("position")
    if pos:
        exp = date.fromisoformat(pos["expiration"])
        dte = (exp - today).days
        if dte < 0:
            return {**base, "action": "reconcile", "why": "the position's expiration has passed: read the broker"}
        if today.isoformat() <= pos["entry_date"]:
            return {**base, "action": "hold", "why": "entry session: exits start the next session", "dte": dte}
        why = exit_reason(float(pos["entry_mid_credit"]), spread_mid, dte)
        if not why:
            return {**base, "action": "hold", "dte": dte,
                    "profit_at": round((1 - TP) * pos["entry_mid_credit"], 2),
                    "stop_at": round((1 + STOP) * pos["entry_mid_credit"], 2)}
        return {**base, "action": "exit", "why": why, "dte": dte, "contracts": pos["contracts"],
                "limit_debit_first": cents_up(spread_mid + ENTRY_CONCESSION),
                "limit_debit_touch": cents_up(touch_debit),
                "note": "exits always go: if the first limit does not fill, send at the touch"}
    if not c["entry_day"]:
        return {**base, "action": "none", "why": "not an entry session", "next_expiration": c["expiration"]}
    if m == "paused":
        return {**base, "action": "none", "why": "paused: no new entries until a live Ryan turn"}
    n = contracts(sleeve_money, spread_mid) if m == "live" else max(1, contracts(sleeve_money, spread_mid))
    if n < 1:
        return {**base, "action": "none", "why": f"one spread's max loss ${(WIDTH - spread_mid) * 100:.0f} is above "
                f"{W_PCS:.0%} of the base (${W_PCS * INVEST_FRAC * sleeve_money:.0f}): no trade this month"}
    first = cents_down(spread_mid - ENTRY_CONCESSION)
    return {**base, "action": "enter", "expiration": c["expiration"], "dte": c["dte"], "contracts": n,
            "max_loss_usd": round((WIDTH - first) * 100 * n, 2),
            "limit_credit_first": first, "limit_credit_touch": cents_down(touch_credit),
            "touch_ok": touch_credit >= TOUCH_FLOOR * spread_mid,
            "profit_at": round((1 - TP) * spread_mid, 2), "stop_at": round((1 + STOP) * spread_mid, 2)}


def model_cost(short_px: float, long_px: float) -> float:
    """The backtest's round-trip crossing cost per share: half a bid/ask per leg (max of 1 cent and
    0.4% of the price), in and out, plus $0.04 a contract each way (options_backtest.Costs)."""
    half = lambda px: max(0.01, 0.004 * float(px))
    return 2 * (half(short_px) + half(long_px)) + 4 * 0.0004


def score(state: dict, min_trades: int = 6) -> dict:
    """Live scorecard. slip = (entry mid - fill credit) + (exit debit - exit mid), per share,
    against the backtest's cost. After min_trades live trades, a mean above 2x the model's goes
    to Ryan ("check": "notify"). A run never pauses on cost by itself."""
    live = [t for t in state.get("trade_log", []) if not t.get("paper")]
    out = {"trades": len(live), "wins": sum(1 for t in live if t["pnl_usd"] > 0),
           "pnl_usd": round(sum(float(t["pnl_usd"]) for t in live), 2), "check": "ok"}
    slips = [(float(t["entry_mid_credit"]) - float(t["fill_credit"])) + (float(t["exit_debit"]) - float(t["exit_mid"]))
             for t in live if t.get("exit_mid") is not None]
    models = [float(t["model_cost"]) for t in live if t.get("model_cost") is not None]
    if slips and models:
        out["slip_per_share"] = round(sum(slips) / len(slips), 4)
        out["model_per_share"] = round(sum(models) / len(models), 4)
        if len(slips) >= min_trades and out["slip_per_share"] > 2 * out["model_per_share"]:
            out["check"] = "notify"
    return out


def pnl(state: dict, short_mid: float | None = None, long_mid: float | None = None) -> dict:
    """U and R for capital.py drawdown. Live trades only; a paper trade is never money."""
    R = sum(float(t["pnl_usd"]) for t in state.get("trade_log", []) if not t.get("paper"))
    U = 0.0
    pos = state.get("position")
    if pos and not pos.get("paper"):
        if short_mid is None or long_mid is None:
            raise ValueError("an open live spread needs --short-mid and --long-mid")
        U = (float(pos["fill_credit"]) - (short_mid - long_mid)) * 100 * int(pos["contracts"])
    return {"unrealized": round(U, 2), "realized": round(R, 2)}


# ----------------------------------------------------------------------------- CLI

def _arg(argv, name, cast=float, default=None):
    return cast(argv[argv.index(name) + 1]) if name in argv else default


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    st = read_state()
    cmd = argv[0]
    if cmd == "plan":
        out = plan(st, now=_arg(argv, "--now", str), spot=_arg(argv, "--spot"), vix=_arg(argv, "--vix"))
    elif cmd == "decide":
        live = json.loads(Path(argv[1]).read_text())
        out = decide(st, live, now=_arg(argv, "--now", str), sleeve_money=_arg(argv, "--sleeve-money"))
    elif cmd == "pnl":
        out = pnl(st, _arg(argv, "--short-mid"), _arg(argv, "--long-mid"))
    elif cmd == "score":
        out = score(st)
    else:
        print(__doc__)
        return 1
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
