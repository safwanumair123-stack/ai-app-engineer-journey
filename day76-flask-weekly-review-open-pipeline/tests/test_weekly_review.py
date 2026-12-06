from datetime import datetime, date, timedelta


import app as app_module


def test_weekly_review_counts_completed_and_missed_this_week():
    now = datetime.now().isoformat()
    old = (datetime.now() - timedelta(days=30)).isoformat()

    commitments = [
        {"status": "Completed", "due_date": "2026-01-01", "updated_at": now},
        {"status": "Missed", "due_date": "2026-01-01", "updated_at": now},
        {"status": "Completed", "due_date": "2026-01-01", "updated_at": old}
    ]

    summary = app_module.get_weekly_review_summary([], commitments)

    assert summary["commitments_completed_this_week"] == 1
    assert summary["commitments_missed_this_week"] == 1


def test_open_pipeline_excludes_closed_enquiries():
    enquiries = [
        {"status": "New", "priority": "High", "estimated_value": 5000, "follow_up_date": ""},
        {"status": "In progress", "priority": "Low", "estimated_value": 3000, "follow_up_date": ""},
        {"status": "Closed", "priority": "High", "estimated_value": 9000, "follow_up_date": ""}
    ]

    summary = app_module.get_weekly_review_summary(enquiries, [])

    assert summary["open_enquiries"] == 2
    assert summary["open_pipeline_value"] == 8000
    assert summary["high_priority_open_enquiries"] == 1


def test_weekly_review_counts_overdue_items():
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    now = datetime.now().isoformat()

    enquiries = [
        {"status": "New", "priority": "Low", "estimated_value": 100, "follow_up_date": yesterday}
    ]

    commitments = [
        {"status": "Open", "due_date": yesterday, "updated_at": now}
    ]

    summary = app_module.get_weekly_review_summary(enquiries, commitments)

    assert summary["overdue_follow_ups"] == 1
    assert summary["overdue_commitments"] == 1