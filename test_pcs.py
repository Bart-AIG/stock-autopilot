"""Checks for pcs.py. Run: python test_pcs.py

1. The live formulas reproduce the backtest on all 106 monthly SPY cycles (2017-12 to 2026-10):
   the short strike, the expiration calendar, the entry session, and the exit (which rule fires
   and on which session) of options_exits_test.py's "50% profit + 2x stop + close at 7 days".
2. The live calendar (sleeves.is_session) on the dates the routine will meet next.
3. Sizing, modes, the decide() flow and the U / R figures for capital.py.
"""

import json
from datetime import date

import pandas as pd

import pcs

CYCLES = json.load(open("data/options/spy_put_cycles.json"))["cycles"]
SPY_DAYS = set(pd.read_csv("data/bottom/SPY.csv", usecols=["date"]).date)


LAST_DAY = max(SPY_DAYS)


def hist_session(d: date) -> bool:
    """SPY's real trading days; past the end of the file, the live calendar."""
    if d.isoformat() > LAST_DAY:
        import sleeves
        return sleeves.is_session(d)
    return d.isoformat() in SPY_DAYS


def test_strikes_match_backtest():
    for c in CYCLES:
        k = [l["strike"] for l in c["legs"] if l["z"] == 0.5][0]
        s, l = pcs.strikes(c["spot"], c["vix"], c["dte"])
        assert s == k and l == k - 5, (c["entry"], s, k)


def test_calendar_matches_backtest():
    prev = pcs.monthly_expiration(2017, 12, hist_session)
    for c in CYCLES:
        exp = date.fromisoformat(c["exp"])
        assert pcs.monthly_expiration(exp.year, exp.month, hist_session) == exp, c["exp"]
        entry = pcs.next_session(prev, hist_session)
        assert entry.isoformat() == c["entry"], (c["entry"], entry)
        cy = pcs.cycle(entry, hist_session)
        assert cy["entry_day"] and cy["expiration"] == c["exp"] and cy["dte"] == c["dte"], (c["entry"], cy)
        # the session after the entry is not an entry day
        assert not pcs.cycle(pcs.next_session(entry, hist_session), hist_session)["entry_day"]
        prev = exp


def test_exits_match_backtest():
    import options_exits_test as T
    from options_backtest import Costs, load
    df = load()
    cyc = T.paths(df, T.closes())
    ref = T.run(cyc, Costs(1.0), tp=pcs.TP, stop=pcs.STOP, dte_exit=pcs.DTE_EXIT)
    assert len(ref) == len(cyc) == 106
    for c, (_, r) in zip(cyc, ref.iterrows()):
        gross = c["Ps"] - c["Pl"]
        why = "expiry"
        for dte, ms, ml in c["marks"]:
            hit = pcs.exit_reason(gross, ms - ml, dte)
            if hit:
                why = hit
                break
        assert why == r.why, (c["entry"], why, r.why)


def test_live_calendar():
    cy = pcs.cycle(date(2026, 12, 21))
    assert cy == {"today": "2026-12-21", "entry_day": True, "expiration": "2027-01-15", "dte": 25}, cy
    assert not pcs.cycle(date(2026, 12, 16))["entry_day"]
    assert not pcs.cycle(date(2026, 12, 22))["entry_day"]
    assert pcs.cycle(date(2027, 1, 19))["entry_day"]                     # Jan 18 is a holiday
    assert pcs.cycle(date(2027, 1, 19))["expiration"] == "2027-02-19"
    assert pcs.monthly_expiration(2027, 6) == date(2027, 6, 17)           # Juneteenth observed Fri Jun 18
    assert pcs.monthly_expiration(2026, 6) == date(2026, 6, 18)
    assert pcs.cycle(date(2026, 12, 16))["expiration"] == "2026-12-18"


def test_sizing():
    assert pcs.contracts(3640, 1.06) == 1          # 13% of $3,458 = $450 vs $394 of max loss
    assert pcs.contracts(3000, 1.00) == 0          # $371 vs $400: no trade that month
    assert pcs.contracts(6600, 1.00) == 2          # $815 vs $400
    assert pcs.contracts(3640, 5.0) == 0


def _state(status="paper", position=None, log=None):
    return {"status": status, "position": position, "trade_log": log or [], "missed": []}


LIVE = {"spot": 691.85, "vix": 24.57, "short": {"bid": 8.54, "ask": 8.64}, "long": {"bid": 7.48, "ask": 7.58}}
NOW_ENTRY = "2026-12-21T20:30:00Z"      # 15:30 ET, the decision window of the entry session


def _pos(entry_date="2026-12-21", credit=1.06):
    return {"entry_date": entry_date, "expiration": "2027-01-15", "short_strike": 667, "long_strike": 662,
            "contracts": 1, "entry_mid_credit": credit, "fill_credit": credit - 0.02, "paper": False}


def _quotes(spread_mid):
    return {"short": {"bid": 5.0 + spread_mid - 0.05, "ask": 5.0 + spread_mid + 0.05},
            "long": {"bid": 4.95, "ask": 5.05}}


def test_modes():
    assert pcs.mode(_state("paper")) == "paper"
    assert pcs.mode(_state("paused")) == "paused"
    assert pcs.mode(_state("live")) == ("live" if pcs.W_PCS > 0 else "paper")
    assert pcs.mode(_state("awaiting_check")) == "paper"


def test_decide_flow():
    d = pcs.decide(_state("live"), LIVE, now=NOW_ENTRY, sleeve_money=3640)
    assert d["action"] == "enter" and d["contracts"] == 1 and d["expiration"] == "2027-01-15", d
    assert d["limit_credit_first"] == 1.04 and d["limit_credit_touch"] == 0.96 and d["touch_ok"], d
    assert pcs.decide(_state("live"), LIVE, now="2026-12-16T20:30:00Z", sleeve_money=3640)["action"] == "none"
    assert pcs.decide(_state("paused"), LIVE, now=NOW_ENTRY, sleeve_money=3640)["action"] == "none"
    assert pcs.decide(_state("paper"), LIVE, now=NOW_ENTRY, sleeve_money=2000)["contracts"] == 1   # paper logs one
    assert pcs.decide(_state("live"), LIVE, now=NOW_ENTRY, sleeve_money=2000)["action"] == "none"
    # an open position: no exit on its entry session, then profit / stop / time / hold
    p = _pos()
    assert pcs.decide(_state("live", p), _quotes(0.40), now=NOW_ENTRY, sleeve_money=3640)["action"] == "hold"
    nxt = "2026-12-22T20:30:00Z"
    assert pcs.decide(_state("live", p), _quotes(0.52), now=nxt, sleeve_money=3640)["why"] == "profit"
    assert pcs.decide(_state("live", p), _quotes(3.20), now=nxt, sleeve_money=3640)["why"] == "stop"
    assert pcs.decide(_state("live", p), _quotes(1.00), now=nxt, sleeve_money=3640)["action"] == "hold"
    assert pcs.decide(_state("live", p), _quotes(1.00), now="2027-01-08T20:30:00Z", sleeve_money=3640)["why"] == "time"
    assert pcs.decide(_state("paused", p), _quotes(3.50), now=nxt, sleeve_money=3640)["why"] == "stop"  # exits run when paused
    assert pcs.decide(_state("live", p), _quotes(1.0), now="2027-01-19T20:30:00Z", sleeve_money=3640)["action"] == "reconcile"


def test_pnl():
    log = [{"pnl_usd": 50.0, "paper": False}, {"pnl_usd": -200.0, "paper": True}]
    st = _state("live", _pos(), log)
    out = pcs.pnl(st, short_mid=3.0, long_mid=2.5)
    assert out == {"unrealized": round((1.04 - 0.5) * 100, 2), "realized": 50.0}, out
    paper = _state("paper", {**_pos(), "paper": True}, log)
    assert pcs.pnl(paper) == {"unrealized": 0.0, "realized": 50.0}


def test_score():
    t = {"pnl_usd": 40.0, "paper": False, "entry_mid_credit": 1.06, "fill_credit": 1.00,
         "exit_debit": 0.58, "exit_mid": 0.53, "model_cost": 0.05}
    out = pcs.score({"trade_log": [t] * 5})
    assert out["trades"] == 5 and out["check"] == "ok" and abs(out["slip_per_share"] - 0.11) < 1e-9, out
    assert pcs.score({"trade_log": [t] * 6})["check"] == "notify"          # 0.11 > 2 x 0.05 after 6 trades
    assert pcs.score({"trade_log": [{**t, "paper": True}] * 9})["trades"] == 0
    assert abs(pcs.model_cost(8.5, 7.5) - (2 * (0.034 + 0.03) + 0.0016)) < 1e-9


def test_weights_fit_the_base():
    import levx
    import sleeves
    bw = json.load(open("bbw_state.json"))
    bbw_w = sum(float(s.get("weight", 0)) for s in bw.get("strategies", []) if s.get("status") in ("live", "paused"))
    total = sleeves.W_SWING_Q + sleeves.W_SWING_M + bbw_w + levx.W_LEVX + pcs.W_PCS
    assert total <= 1.0 + 1e-9, total


def test_parameters_are_the_tested_ones():
    assert (pcs.WIDTH, pcs.Z, pcs.TP, pcs.STOP, pcs.DTE_EXIT) == (5, 0.5, 0.5, 2.0, 7)


def main():
    for name, f in list(globals().items()):
        if name.startswith("test_") and callable(f):
            f()
            print("ok", name)


if __name__ == "__main__":
    main()
