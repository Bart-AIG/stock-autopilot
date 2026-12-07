"""Tests for option_scout.py (run: python3 test_option_scout.py)."""
import math

import option_scout as osc

# A tiny fixed model so the tests do not depend on the fitted file.
Z = [-2.5, -1.5, -1.0, -0.5, 0.0, 0.0, 0.5, 1.0, 1.5, 2.5]
MODEL = {"vol": {"weights": {"10": {"ewma": 1.0, "m3": 0.0, "y1": 0.0},
                             "63": {"ewma": 0.0, "m3": 0.0, "y1": 1.0}}},
         "shape": {"quantiles": {"21": Z}},
         "earnings": {"pooled_ratios": [-3.0, 3.0]}}


def q(bid, ask, oi=500, delta=None):
    return {"bid": bid, "ask": ask, "oi": oi, "delta": delta}


def test_payoff():
    legs = [{"type": "put", "strike": 100, "qty": -1}, {"type": "put", "strike": 95, "qty": 1}]
    assert osc.payoff(legs, 110) == 0
    assert osc.payoff(legs, 97) == -3
    assert osc.payoff(legs, 80) == -5
    assert osc.payoff([{"type": "call", "strike": 100, "qty": 1}], 112) == 12


def test_weights_interpolate():
    w = osc._weights(MODEL, 36)            # halfway between 10 and 63 by days: (36-10)/53
    t = 26 / 53
    assert abs(w["ewma"] - (1 - t)) < 1e-9 and abs(w["y1"] - t) < 1e-9
    assert osc._weights(MODEL, 5) == MODEL["vol"]["weights"]["10"]
    assert osc._weights(MODEL, 90) == MODEL["vol"]["weights"]["63"]


def test_terminal_prices_scale_and_jumps():
    s = osc.terminal_prices(100, 0.01, 21, MODEL)
    assert len(s) == len(Z)
    assert abs(s[0] - 100 * math.exp(-2.5 * 0.01 * math.sqrt(21))) < 1e-9
    sj = osc.terminal_prices(100, 0.01, 21, MODEL, jumps=[-3.0, 3.0])
    assert len(sj) == 2 * len(Z)
    assert abs(min(sj) - 100 * math.exp(-2.5 * 0.01 * math.sqrt(21) - 0.03)) < 1e-9


def test_demean_removes_drift():
    s = osc.terminal_prices(100, 0.01, 21, {**MODEL, "shape": {"quantiles": {"21": [0.5, 1.5]}}}, demean=True)
    assert abs(math.log(s[0] / 100) + math.log(s[1] / 100)) < 1e-12


def test_fill_and_evaluate_put_credit():
    samples = [110.0] * 8 + [90.0] * 2       # 80% expire above both strikes
    legs = [{"type": "put", "strike": 100, "qty": -1}, {"type": "put", "strike": 95, "qty": 1}]
    quotes = [q(2.00, 2.10), q(1.00, 1.10)]
    e = osc.evaluate(legs, quotes, samples)
    # sell 100P: mid 2.05 - 0.5*0.05 = 2.025; buy 95P: 1.05 + 0.025 = 1.075 -> credit 0.95
    assert abs(e["entry"] - (-0.95)) < 1e-9
    win = 100 * 0.95 - 0.08
    lose = 100 * (-5 + 0.95 - 0.025 - 0.025) - 0.08      # both legs in the money: closing cost
    assert abs(e["ev"] - (0.8 * win + 0.2 * lose)) < 1e-6
    assert abs(e["pop"] - 0.8) < 1e-9
    assert osc.max_loss("put_credit", legs, e["entry"]) == 100 * (5 - 0.95)
    assert osc.breakeven("put_credit", legs, e["entry"]) == 100 - 0.95


def test_liquidity_gate():
    assert osc.liquid(q(1.00, 1.05))
    assert not osc.liquid(q(1.00, 1.30))                 # 26% of mid
    assert not osc.liquid(q(1.00, 1.05, oi=10))
    assert not osc.liquid(q(0.00, 0.05), selling=True)   # nothing to sell into
    assert not osc.liquid(q(0, 0))


def test_market_prob_above():
    # A chain whose call prices fall 0.30 per $1 of strike around 100 -> 30% above.
    calls = [dict(strike=k, bid=p - 0.01, ask=p + 0.01) for k, p in ((98, 3.0), (99, 2.7), (100, 2.4), (101, 2.1))]
    assert abs(osc.market_prob_above(calls, 99.5) - 0.30) < 1e-9
    assert osc.market_prob_above(calls, 120) is None
    # Below the spot the puts decide: put mids rise 0.01 per $1 of strike around 90 -> 1% below,
    # 99% above, even when the deep in-the-money call mids are noisy (they would say 70%).
    puts = [dict(strike=k, bid=p - 0.01, ask=p + 0.01) for k, p in ((88, 0.10), (89, 0.11), (90, 0.12), (91, 0.13))]
    noisy = [dict(strike=k, bid=p - 1, ask=p + 1) for k, p in ((89, 12.0), (90, 11.3))]
    assert abs(osc.market_prob_above(noisy, 89.5) - 0.70) < 1e-9
    assert abs(osc.market_prob_above(noisy, 89.5, puts, spot=100.0) - 0.99) < 1e-9
    assert abs(osc.market_prob_above(noisy, 89.5, puts, spot=80.0) - 0.70) < 1e-9   # above spot: calls


def test_score_expiry_filters():
    # Calls/puts around 100; our model is narrow (low vol), so selling far puts shows edge and
    # buying far calls does not. Every survivor must clear MIN_POP and a positive stressed EV.
    calls = {k: q(max(0.05, 100 - k + 2) - 0.02, max(0.05, 100 - k + 2) + 0.02) for k in (95, 100, 105, 110)}
    puts = {k: q(max(0.05, k - 100 + 2) - 0.02, max(0.05, k - 100 + 2) + 0.02) for k in (80, 85, 90, 95, 100)}
    plays = osc.score_expiry("TEST", "2027-01-15", 30, 21, 100.0, 0.005, calls, puts, MODEL)
    assert plays, "expected at least one play"
    for p in plays:
        assert osc.MIN_POP <= p["pop"] <= osc.MAX_POP and p["ev_worst"] > 0 and p["ev"] >= p["ev_worst"]
        assert p["kind"] != "long_call"
    # A far put with a real bid: our narrow model calls selling it near-certain, so the 95% cap
    # drops it; without the cap it comes back
    far = {**puts, 85: q(0.20, 0.22), 80: q(0.10, 0.11)}
    capped = osc.score_expiry("TEST", "2027-01-15", 30, 21, 100.0, 0.005, calls, far, MODEL)
    uncapped = osc.score_expiry("TEST", "2027-01-15", 30, 21, 100.0, 0.005, calls, far, MODEL, max_pop=1.0)
    assert all(p["pop"] <= osc.MAX_POP for p in capped)
    assert any(p["pop"] > osc.MAX_POP and p["legs"][0]["strike"] == 85 for p in uncapped)
    # DTE outside the window -> nothing
    assert osc.score_expiry("TEST", "x", 5, 3, 100.0, 0.005, calls, puts, MODEL) == []


def test_best_per_symbol():
    plays = [{"sym": "A", "edge_30d": 0.1, "pop": 0.7}, {"sym": "A", "edge_30d": 0.09, "pop": 0.7},
             {"sym": "B", "edge_30d": 0.05, "pop": 0.8}]
    out = osc.best_per_symbol(plays, top=5)
    assert [p["sym"] for p in out] == ["A", "B"]


def test_earnings_jumps_pool_fallback():
    assert osc.earnings_jumps([1.0, 2.0], MODEL) == MODEL["earnings"]["pooled_ratios"]
    assert osc.earnings_jumps([1.0, 2.0, 3.0, 4.0], MODEL) == [1.0, 2.0, 3.0, 4.0]


def test_rsi_matches_sleeves_and_setup_state():
    from analyze import compute_rsi
    import random
    random.seed(7)
    px = [100.0]
    for _ in range(259):
        px.append(px[-1] * (1 + random.uniform(-0.02, 0.021)))
    assert osc.rsi(px[-60:], 2) == compute_rsi(px[-60:], 2)
    up = [100 + i * 0.5 for i in range(250)] + [224.0, 221.0, 218.0]     # sharp dip in an uptrend
    assert osc.setup_state(up) == "dip"
    assert osc.setup_state([300 - i * 0.5 for i in range(250)]) == "none"   # falling: below the 200-day


def test_dip_shape_used_when_present():
    m = {**MODEL, "shape": {"quantiles": {"21": [0.0, 0.0]}, "dip_quantiles": {"21": [1.0, 1.0]}}}
    assert osc.terminal_prices(100, 0.01, 21, m, state="dip")[0] > 100
    assert osc.terminal_prices(100, 0.01, 21, m)[0] == 100


def test_variance_inputs():
    rets = [0.01 * (1 if i % 2 else -1) for i in range(300)]
    vi = osc.variance_inputs(rets)
    assert abs(vi["y1"] - 1e-4) < 1e-12 and abs(vi["m3"] - 1e-4) < 1e-12 and abs(vi["ewma"] - 1e-4) < 1e-9
    assert osc.variance_inputs(rets[:100]) is None


def test_parse_alpaca_and_parity_spot():
    import option_scout_run as run
    from datetime import date
    snaps = {"ABC270115C00100000": {"latestQuote": {"bp": 6.0, "ap": 6.2}, "greeks": {"delta": 0.55}},
             "ABC270115P00100000": {"latestQuote": {"bp": 4.9, "ap": 5.1}, "greeks": {"delta": -0.45}},
             "ABC270115C00105000": {"latestQuote": {"bp": 3.9, "ap": 4.1}},
             "ABC270115P00105000": {"latestQuote": {"bp": 7.9, "ap": 8.1}},
             "bad": {}}
    contracts = [{"symbol": "ABC270115C00100000", "open_interest": "1200"},
                 {"symbol": "ABC270115P00100000", "open_interest": None}]
    ch = run.parse_alpaca(snaps, contracts)
    assert set(ch) == {"2027-01-15"}
    c, p = ch["2027-01-15"]["calls"], ch["2027-01-15"]["puts"]
    assert c[100.0]["oi"] == 1200 and p[100.0]["oi"] == 0 and c[105.0]["oi"] == 0
    assert c[100.0]["bid"] == 6.0 and p[105.0]["ask"] == 8.1 and c[100.0]["delta"] == 0.55
    today = date(2026, 12, 7)
    t = (date(2027, 1, 15) - today).days / 365
    s = run.parity_spot(ch, today, 101.0, r=0.0)
    # strikes 100 and 105: 6.1 - 5.0 + 100 = 101.1 and 4.0 - 8.0 + 105 = 101.0 -> median of two = the upper
    assert abs(s - 101.1) < 1e-9
    assert run.parity_spot(ch, date(2027, 1, 12), 101.0) is None      # under 7 days: not used
    assert abs(run.parity_spot(ch, today, 101.0, r=0.04) - (1.1 + 100 * math.exp(-0.04 * t))) < 1e-9


if __name__ == "__main__":
    n = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            n += 1
    print(f"test_option_scout: {n} tests passed")
