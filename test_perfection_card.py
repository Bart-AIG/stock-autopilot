"""Tests for perfection_card.py (the Put watch routine's card). Run: python3 test_perfection_card.py"""
import perfection_card as pc

pc.owned = lambda: {"COST": "you (joint)"}     # tests never read the repo's holdings files


def name(sma50, sma200, prev_close, high20=133.13, label="PRICED FOR PERFECTION", above=18,
         prev_date="2026-11-30"):
    days = ["2026-10-%02d" % d for d in range(20, 32)] + ["2026-11-%02d" % d for d in range(1, 31)]
    days = [d for d in days if d[5:7] != "10" or d[8:] <= "31"][-24:-1] + [prev_date]
    flags = [[d, i >= 24 - above] for i, d in enumerate(days)]
    return {"label": label, "sma50": sma50, "sma200": sma200, "price": prev_close, "last_close": prev_close,
            "above50_20": above, "above": flags, "levels": {"invalidation": high20},
            "tail": [["2026-11-27", prev_close + 1, sma50 - 0.1], [prev_date, prev_close, sma50]]}


WATCH = {"names": {
    "WMT": name(119.42, 110.0, 121.0),
    "COST": name(1000.0, 950.0, 1010.0),
    "TSLA": name(380.0, 381.0, 420.0),
    "AAPL": name(300.0, 250.0, 350.0, label="STRETCHED"),
}, "earnings": {"WMT": "2027-02-18"}}
PUTS = {"WMT": {"expiry": "2027-02-19", "quotes": [
    {"strike": 110, "bid": 1.03, "ask": 1.15, "open_interest": 1829, "delta": -0.12},
    {"strike": 115, "bid": 1.79, "ask": 1.92, "open_interest": 869, "delta": -0.19},
    {"strike": 120, "bid": 3.0, "ask": 4.0, "open_interest": 50, "delta": -0.3}]}}


def run(quotes, state=None, held=(), today="2026-12-01", puts=PUTS):
    from datetime import date
    return pc.build(WATCH, state or {"signals": {}}, quotes, puts, list(held), today,
                    date.fromisoformat(today).weekday())


def test_fresh_break_gives_one_exact_put():
    card, st, notify, title = run({"WMT": 118.7, "COST": 1005.0, "TSLA": 415.0})
    assert notify and "BUY WMT put" in title
    assert "WMT Feb 19 2027 $115 put" in card and "Limit about $1.85" in card and "$185" in card
    assert "closes above $133.13" in card and "Jan 20 2027" in card
    assert "Earnings Feb 18 2027" in card                       # earnings inside the put's life
    assert st["signals"]["WMT"]["levels"]["target"] == round(min(110.0, 119.42 * 0.9), 2)


def test_no_break_is_silent():
    card, st, notify, title = run({"WMT": 121.5, "COST": 1005.0, "TSLA": 415.0})
    assert not notify and "nothing to do" in title
    assert "| WMT | $121.50 | $119.42 | 1.7% |" in card          # on the watch table
    assert "already held long: COST (you (joint))" in card and "| COST |" not in card


def test_owned_name_gets_no_put():
    card, st, notify, _ = run({"COST": 990.0})
    assert "COST" not in st["signals"] and "you (joint) hold it long" in card


def test_late_and_stretched_names_never_signal():
    # TSLA closes under both lines (late); AAPL is only STRETCHED
    card, st, notify, _ = run({"TSLA": 370.0, "AAPL": 290.0})
    assert not st["signals"] and not notify


def test_not_an_uptrend_no_signal_and_not_watched():
    saved = WATCH["names"]["WMT"]
    WATCH["names"]["WMT"] = name(119.42, 110.0, 121.0, above=10)
    try:
        card, st, _, _ = run({"WMT": 118.7})
        assert not st["signals"]
        card, _, _, _ = run({"WMT": 121.5})
        assert "| WMT |" not in card            # a break would not count, so it is not watched
    finally:
        WATCH["names"]["WMT"] = saved


def test_held_put_sell_rules_fire_once():
    _, st, _, _ = run({"WMT": 118.7})
    held = [{"sym": "WMT", "expiry": "2027-02-19", "strike": 115, "quantity": 1, "avg_price": 1.85}]
    card, st2, notify, title = run({"WMT": 135.0}, state=st, held=held, today="2026-12-02")
    assert notify and "SELL WMT put" in title and "**SELL WMT Feb 19 2027 $115 put x1**" in card
    card, st3, notify, _ = run({"WMT": 135.5}, state=st2, held=held, today="2026-12-03")
    assert not notify                                              # same exit, no second push
    card, _, _, _ = run({"WMT": 116.0}, state=st, held=held, today="2026-12-02")
    assert "HOLD" in card


def test_untaken_signal_drops_after_three_sessions():
    _, st, _, _ = run({"WMT": 118.7})
    _, st, _, _ = run({"WMT": 117.0}, state=st, today="2026-12-02")
    assert "WMT" in st["signals"]
    _, st, _, _ = run({"WMT": 117.0}, state=st, today="2026-12-04")
    assert "WMT" not in st["signals"]


def test_monday_and_first_run_notify():
    _, _, notify, title = run({"WMT": 121.5}, today="2026-12-07")
    assert notify and "weekly" in title
    _, _, notify, _ = pc.build(WATCH, {}, {"WMT": 121.5}, {}, [], "2026-12-02", 2)
    assert notify


def test_no_liquid_put_says_skip():
    bad = {"WMT": {"expiry": "2027-02-19", "quotes": [{"strike": 115, "bid": 1.0, "ask": 2.0, "open_interest": 5}]}}
    card, st, notify, _ = run({"WMT": 118.7}, puts=bad)
    assert notify and "No put to buy" in card and "error" in st["signals"]["WMT"]["put"]


def test_expiry_choice():
    import perfection as pf
    d = ["2026-12-04", "2026-12-18", "2027-01-15", "2027-02-19", "2027-02-26", "2027-03-19", "2027-06-17"]
    assert pf.pick_expiry(d, "2026-12-01") == "2027-02-19"         # monthly beats the closer weekly
    assert pf.pick_expiry(["2026-12-04"], "2026-12-01") is None


if __name__ == "__main__":
    n = 0
    for k, fn in sorted(globals().items()):
        if k.startswith("test_") and callable(fn):
            fn()
            n += 1
            print("ok", k)
    print(f"{n} tests passed")
