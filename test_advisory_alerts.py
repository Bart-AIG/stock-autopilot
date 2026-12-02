"""advisory_alerts.json: live-session decision-trigger alerts never score risk points."""
import json

import risk_watch


def _alerts():
    return [
        {"alert_id": "3204d5d1-ab58-4c83-b738-ca61b4b0af7a", "symbol": "QQQ", "enabled": True,
         "condition_type": "price_below", "condition": {"target_price": "661"}},
        {"alert_id": "489097c3-4966-45ea-81dc-61d16a1b7736", "symbol": "QQQ", "enabled": True,
         "condition_type": "price_above", "condition": {"target_price": "677"}},
    ]


def test_repo_file_lists_both_trim_triggers():
    ids = risk_watch.advisory_alert_ids()
    assert {a["alert_id"] for a in _alerts()} <= ids


def test_skipped_alerts_score_nothing():
    ids = risk_watch.advisory_alert_ids()
    below = risk_watch.grade(_alerts(), {"QQQ": 650.0}, ignore_ids=ids)
    above = risk_watch.grade(_alerts(), {"QQQ": 690.0}, ignore_ids=ids)
    assert below["score"] == 0 and above["score"] == 0


def test_unskipped_they_would_have_scored():
    # Why the file exists: the 661 alert takes the 3-point QQQ ladder weight and the
    # 677 alert would count a risk point on a rally.
    assert risk_watch.grade(_alerts(), {"QQQ": 650.0}, ignore_ids=set())["score"] == 3
    assert risk_watch.grade(_alerts(), {"QQQ": 690.0}, ignore_ids=set())["score"] == 1


def test_default_ignore_includes_advisory():
    assert risk_watch.grade(_alerts(), {"QQQ": 650.0})["score"] == 0


def test_missing_or_bad_file_is_empty(tmp_path):
    assert risk_watch.advisory_alert_ids(tmp_path / "nope.json") == set()
    bad = tmp_path / "bad.json"
    bad.write_text("{not json")
    assert risk_watch.advisory_alert_ids(bad) == set()
    odd = tmp_path / "odd.json"
    odd.write_text(json.dumps({"alerts": {"x": "not-a-dict", "y": {"alert_id": "abc"}}}))
    assert risk_watch.advisory_alert_ids(odd) == {"abc"}
