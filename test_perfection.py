"""Tests for perfection.py (the priced-to-perfection engine). Run: python3 test_perfection.py"""
import math

import perfection as pf


def test_reverse_dcf_round_trips():
    for p in (8, 13.7, 20, 35, 60, 120):
        g = pf.implied_growth(p)
        assert abs(pf.pfcf_at_growth(g) - p) < 1e-6, (p, g)


def test_reverse_dcf_known_points():
    # 0% growth at 9% / 3% terminal is a P/FCF of about 13.7; more multiple needs more growth
    assert abs(pf.implied_growth(13.7)) < 0.005
    assert pf.implied_growth(50) > pf.implied_growth(30) > pf.implied_growth(20) > 0
    assert pf.implied_growth(-5) is None and pf.implied_growth(None) is None
    assert pf.implied_growth(1e9) == pf.G_BOUNDS[1]


def test_wmt_like_name_is_priced_for_perfection():
    c = pf.checks(gap_pct=-44.6, gap_conf="HIGH", pfcf=78.9, growth_fwd_pct=5.7, growth_hist_pct=5.3,
                  fwd_upside_pct=-21, fwd_conf="HIGH", street_upside_pct=3.9, ret_12m=0.2, ext_200=1.1)
    assert c["history"] and c["implied"] and c["forward"] and not c["street"] and not c["runup"]
    assert c["label"] == "PRICED FOR PERFECTION" and c["score"] == 3


def test_fast_grower_is_not_flagged_on_implied_growth():
    # an NVDA-like name: P/FCF 50 needs ~17%/yr, analysts expect 90% next year
    c = pf.checks(pfcf=50, growth_fwd_pct=90, growth_hist_pct=67)
    assert c["implied"] is False and c["label"] == "NONE"


def test_run_up_alone_is_not_a_label():
    c = pf.checks(ret_12m=2.5, ext_200=1.9, street_upside_pct=-10)
    assert c["runup"] and c["street"] and c["label"] == "NONE"


def test_low_confidence_history_is_not_measured():
    c = pf.checks(gap_pct=-60, gap_conf="LOW")
    assert c["history"] is None and c["label"] == "NONE"


def test_sales_multiple_counts_without_fcf():
    c = pf.checks(pfcf=-20, ev_sales=52, ret_12m=1.4)
    assert c["implied"] and c["runup"] and c["label"] == "PRICED FOR PERFECTION"
    assert pf.checks(pfcf=None, ev_sales=12)["implied"] is False


def test_beyond_needs_valuation_reason():
    c = pf.checks(gap_pct=-30, gap_conf="MED", price=110, target_high=100, street_upside_pct=-15)
    assert c["beyond"] and c["label"] == "BEYOND PERFECTION"
    c = pf.checks(gap_pct=-5, gap_conf="MED", price=110, target_high=100, street_upside_pct=-15)
    assert c["beyond"] and c["label"] == "NONE"


def _series(n, start=100.0, step=0.001):
    return [start * (1 + step) ** i for i in range(n)]


def test_trend_states_and_levels():
    up = _series(300)
    t = pf.trend(up)
    assert t["state"] == "INTACT" and t["sma50_rising"]
    lv = pf.levels(t, fair=50, street_target=t["close"] * 0.9, fwd_target=t["close"] * 1.2)
    assert lv["trigger"] < t["close"] and lv["invalidation"] >= round(t["close"], 2)
    names = [o["name"] for o in lv["objectives"]]
    assert "forward target" not in names                  # above the price: not an objective
    assert [o["price"] for o in lv["objectives"]] == sorted((o["price"] for o in lv["objectives"]), reverse=True)
    crack = up[:-1] + [pf.sma(up, 50) * 0.97]              # last close just under the 50-day
    assert pf.trend(crack)["state"] == "CRACKING"
    broken = up[:-1] + [pf.sma(up, 200) * 0.9]
    assert pf.trend(broken)["state"] == "BROKEN"
    assert pf.trend(up[:150]) is None


def test_trend_reads_no_future():
    xs = _series(320)
    a = pf.trend(xs[:260])
    xs[260:] = [1.0] * 60                                    # a crash after day 259 changes nothing before it
    assert pf.trend(xs[:260]) == a


def test_revenue_cagr():
    inc = [{"fiscalYear": str(2015 + i), "revenue": 100 * 1.1 ** i} for i in range(8)]
    assert math.isclose(pf.revenue_cagr_pct(inc), 10.0, rel_tol=1e-9)
    assert pf.revenue_cagr_pct(inc[:4]) is None


def test_events_fire_once_and_on_close():
    prev = {"WMT": {"label": "PRICED FOR PERFECTION", "below_trigger": False}}
    cur = {"WMT": {"label": "PRICED FOR PERFECTION", "below_trigger": True, "trigger": 97},
           "COST": {"label": "BEYOND PERFECTION", "below_trigger": False, "trigger": 900}}
    ev = pf.events(prev, cur, final=False)
    kinds = {(e["sym"], e["kind"]) for e in ev}
    assert ("WMT", "heads_up") in kinds and ("COST", "listed") in kinds
    ev = pf.events(prev, cur, final=True)
    assert ("WMT", "trigger") in {(e["sym"], e["kind"]) for e in ev}
    same = {"WMT": {"label": "PRICED FOR PERFECTION", "below_trigger": True}}
    assert pf.events(same, {"WMT": cur["WMT"]}, final=True) == []
    gone = pf.events(prev, {"WMT": {"label": "NONE", "below_trigger": False, "trigger": 1}}, final=True)
    assert gone and gone[0]["kind"] == "delisted"


if __name__ == "__main__":
    n = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            n += 1
            print("ok", name)
    print(f"{n} tests passed")
