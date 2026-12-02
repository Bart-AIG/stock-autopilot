"""Tests for ant_lockup.py (the Anthropic lock-up release watch) and its reminder decisions.

Run: python3 test_ant_lockup.py   (or pytest test_ant_lockup.py)
The fixed dates are checked against the dates the prospectus itself prints beside each tranche
(424B4 filed 2026-11-19, 'Shares Eligible for Future Sale'), so a calendar bug cannot hide.
"""
import copy
import json
from datetime import date
from pathlib import Path

import ant_lockup as A

HERE = Path(__file__).parent
CFG = json.loads((HERE / "ant_lockup.json").read_text())
D = date.fromisoformat


def rows_for(today="2026-12-01", found=None, cfg=None, price=106.45, adv=300.0):
    return A.schedule(cfg or CFG, found or {}, D(today), price, adv)


def by_id(rows):
    return {r["id"]: r for r in rows}


def test_fixed_dates_match_the_prospectus():
    r = by_id(rows_for())
    # The prospectus prints these beside the tranches: (December 15, 2026), (January 5, 2027),
    # (January 19, 2027), (February 2, 2027); and day one is November 19, 2026.
    assert r["T00"]["date"] == D("2026-11-19")
    assert r["T01"]["date"] == D("2026-12-15")
    assert r["T02"]["date"] == D("2027-01-05")
    assert r["T03"]["date"] == D("2027-01-19")
    assert r["T04"]["date"] == D("2027-02-02")


def test_backstops_free_after_the_close_of_day_180_and_365():
    r = by_id(rows_for())
    assert r["T11"]["date"] == D("2027-05-18") and r["T11"]["no_later_than"]   # day 180 = Mon May 17
    assert r["T22"]["date"] == D("2027-11-19") and r["T22"]["no_later_than"]   # day 365 = Thu Nov 18


def test_unknown_earnings_tranches_have_no_date_but_keep_their_order():
    rows = rows_for()
    r = by_id(rows)
    assert r["T05"]["date"] is None and r["T12"]["date"] is None
    ids = [x["id"] for x in rows]
    assert ids.index("T04") < ids.index("T05") < ids.index("T10") < ids.index("T11") < ids.index("T12")


def test_second_full_session_after_an_after_close_release():
    # Thu Feb 25, 2027 after the close: Fri Feb 26 is the first full day, Mon Mar 1 the second.
    assert A.second_full_session(D("2027-02-25"), "amc") == D("2027-03-01")
    # Before the open, the release day itself is the first full day.
    assert A.second_full_session(D("2027-02-25"), "bmo") == D("2027-02-26")
    # A Friday release: Mon then Tue (Feb 15, 2027 is Presidents' Day, so Feb 12 -> Feb 16, 17).
    assert A.second_full_session(D("2027-02-12"), "amc") == D("2027-02-17")


def test_fy26_date_sets_six_releases():
    found = {"FY26": {"date": "2027-02-25", "timing": "amc", "source": "sec"}}
    r = by_id(rows_for(found=found))
    assert r["T05"]["date"] == D("2027-03-01") and r["T05"]["confirmed"]
    assert r["T06"]["date"] == D("2027-03-10")       # Feb 25 + 13 = Wed Mar 10
    assert r["T07"]["date"] == D("2027-03-24")       # + 27
    assert r["T08"]["date"] == D("2027-04-07")       # + 41
    assert r["T09"]["date"] == D("2027-04-21")       # + 55
    assert r["T10"]["date"] == D("2027-05-05")       # + 69


def test_fmp_dates_are_estimates_not_confirmed():
    found = {"FY26": {"date": "2027-02-25", "timing": "amc", "source": "fmp"}}
    assert not by_id(rows_for(found=found))["T05"]["confirmed"]


def test_override_beats_what_the_job_found():
    cfg = copy.deepcopy(CFG)
    cfg["events"]["FY26"]["override"] = "2027-03-04"
    found = {"FY26": {"date": "2027-02-25", "timing": "amc", "source": "fmp"}}
    r = by_id(rows_for(found=found, cfg=cfg))
    assert r["T05"]["date"] == D("2027-03-08") and r["T05"]["confirmed"]


def test_q1_tranche_is_the_earlier_of_results_and_day_180():
    early = {"Q1": {"date": "2027-05-06", "timing": "amc", "source": "sec"}}
    r = by_id(rows_for(found=early))
    assert r["T11"]["date"] == D("2027-05-10") and not r["T11"]["no_later_than"]
    late = {"Q1": {"date": "2027-05-20", "timing": "amc", "source": "sec"}}
    assert by_id(rows_for(found=late))["T11"]["date"] == D("2027-05-18")


def test_holiday_rolls_a_day_count_forward():
    cfg = copy.deepcopy(CFG)
    cfg["tranches"] = [{"id": "X", "rule": {"type": "days_after_prospectus", "days": 37},
                        "shares_m": 100, "who": "test"}]
    assert rows_for(cfg=cfg)[0]["date"] == D("2026-12-28")   # Nov 18 + 37 = Christmas -> Mon Dec 28


def test_risk_tiers_and_float_math():
    r = by_id(rows_for())
    assert r["T01"]["float_before_m"] == 1127 + 315
    assert abs(r["T01"]["pct_of_float"] - 303 / 1442) < 1e-9 and r["T01"]["tier"] == A.MEDIUM
    assert r["T05"]["tier"] == A.HIGH and abs(r["T05"]["pct_of_float"] - 1700 / 2754) < 1e-9
    assert r["T11"]["tier"] == A.HIGH
    assert r["T07"]["tier"] == A.LOW
    assert abs(r["T01"]["value_bn"] - 303 * 106.45 / 1000) < 1e-9
    assert abs(r["T01"]["days_volume"] - 1.01) < 1e-9


def test_tradable_now_counts_only_released():
    rows = rows_for("2026-12-15")
    assert A.tradable_now(rows, CFG) == 1127 + 315 + 303
    assert A.next_release(rows, D("2026-12-15"))["id"] == "T02"


def _keys(today, sent=()):
    return [n["key"] for n in A.due_notices(rows_for(today), D(today), set(sent))]


def test_medium_release_reminders_fire_5_1_0_sessions_before():
    assert _keys("2026-12-07") == []                    # 6 sessions to go
    assert _keys("2026-12-08") == ["T01:L5"]
    assert _keys("2026-12-09", ["T01:L5"]) == []
    assert _keys("2026-12-14", ["T01:L5"]) == ["T01:L1"]
    assert _keys("2026-12-15", ["T01:L5", "T01:L1"]) == ["T01:L0"]


def test_a_missed_run_sends_only_the_latest_reminder():
    n = A.due_notices(rows_for("2026-12-14"), D("2026-12-14"), set())
    assert [x["key"] for x in n] == ["T01:L1"] and "T01:L5" in n[0]["suppress"]


def test_weekend_counts_monday_as_the_next_session():
    # Sat Dec 12: Dec 14, 15 to go = 2 sessions, so only the 5-session point is due.
    assert _keys("2026-12-12") == ["T01:L5"]


def test_recap_two_sessions_after_and_not_after_the_window():
    sent = ["T01:L5", "T01:L1", "T01:L0"]
    assert _keys("2026-12-16", sent) == []
    assert _keys("2026-12-17", sent) == ["T01:recap"]
    assert _keys("2026-12-23", sent) == []              # 6 sessions after: dropped


def test_high_release_gets_four_reminders():
    found = {"FY26": {"date": "2027-02-25", "timing": "amc", "source": "sec"}}
    rows = A.schedule(CFG, found, D("2027-02-12"), 100.0, 300.0)
    keys = [n["key"] for n in A.due_notices(rows, D("2027-02-12"), set())]
    assert "T05:L10" in keys                            # Mar 1 is 10 sessions after Feb 12 (Feb 15 holiday)


def test_date_found_notice_once_per_date():
    found = {"FY26": {"date": "2027-02-25", "timing": "amc", "source": "fmp"}}
    rows = rows_for(found=found)
    n = A.date_found_notices(rows, CFG, found, set())
    assert [x["key"] for x in n] == ["event:FY26:2027-02-25"] and len(n[0]["tranches"]) == 6
    assert A.date_found_notices(rows, CFG, found, {"event:FY26:2027-02-25"}) == []
    moved = {"FY26": {"date": "2027-03-04", "timing": "amc", "source": "sec"}}
    assert [x["key"] for x in A.date_found_notices(rows_for(found=moved), CFG, moved,
                                                   {"event:FY26:2027-02-25"})] == ["event:FY26:2027-03-04"]


def test_watch_dates_remind_3_sessions_before_and_on_the_day():
    keys = lambda t, s=(): [n["key"] for n in A.watch_notices(CFG, D(t), set(s))]
    assert keys("2027-05-14") == []
    assert keys("2027-05-17") == ["W01:L3"]
    assert keys("2027-05-20", ["W01:L3"]) == ["W01:L0"]


def test_filing_classification():
    assert A.classify_filing("S-3ASR") == "supply"
    assert A.classify_filing("424B7") == "supply"
    assert A.classify_filing("144") == "sale_notice"
    assert A.classify_filing("8-K", "2.02,9.01") == "earnings"
    assert A.classify_filing("8-K", "8.01") == "info"
    assert A.classify_filing("4") is None and A.classify_filing("3") is None


def test_earnings_date_from_an_8k():
    filings = [
        {"form": "8-K", "items": "1.01,3.02,8.01", "filingDate": "2026-11-25", "acceptanceDateTime": "2026-11-25T16:30:00.000Z"},
        {"form": "8-K", "items": "2.02,9.01", "filingDate": "2027-02-25", "acceptanceDateTime": "2027-02-25T16:05:12.000Z"},
        {"form": "8-K", "items": "2.02,9.01", "filingDate": "2027-05-06", "acceptanceDateTime": "2027-05-06T07:00:00.000Z"},
    ]
    got = A.earnings_from_filings(filings, CFG)
    assert got["FY26"] == {"date": "2027-02-25", "timing": "amc", "source": "sec"}
    assert got["Q1"]["timing"] == "bmo" and "Q2" not in got


def test_tranche_sizes_match_the_prospectus_totals():
    total = {r["id"]: r["shares_m"] for r in CFG["tranches"]}
    assert total["T00"] == 315 and total["T01"] == 303 and total["T03"] == 353
    assert total["T05"] == 1700 and total["T11"] == 3000 and total["T22"] == 1900
    for r in CFG["tranches"]:
        if "class_a_m" in r and r["id"] not in ("T00",):
            assert abs(r["class_a_m"] + r["class_n_m"] - r["shares_m"]) <= 70, r["id"]   # prospectus rounds to 0.1B


if __name__ == "__main__":
    tests = [(k, v) for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    for name, fn in tests:
        fn()
        print("ok", name)
    print(f"{len(tests)} tests passed")
