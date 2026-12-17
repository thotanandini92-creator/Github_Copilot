from datetime import date, timedelta

import pytest

from leave_manager import LeaveManager


TODAY = date(2026, 1, 1)


def test_inclusive_calendar_day_count_and_threshold_boundary():
    manager = LeaveManager()

    at_threshold = manager.apply_leave(
        "E1", TODAY + timedelta(days=1), TODAY + timedelta(days=5), TODAY
    )
    over_threshold = manager.apply_leave(
        "E2", TODAY + timedelta(days=1), TODAY + timedelta(days=6), TODAY
    )

    assert at_threshold == {
        "employee_id": "E1",
        "start_date": "2026-01-02",
        "end_date": "2026-01-06",
        "days": 5,
        "status": "APPROVED",
    }
    assert over_threshold["days"] == 6
    assert over_threshold["status"] == "PENDING_MANAGER_APPROVAL"


def test_one_day_request_is_inclusive_and_approved():
    manager = LeaveManager()
    request_date = TODAY + timedelta(days=1)

    result = manager.apply_leave("E1", request_date, request_date, TODAY)

    assert result["days"] == 1
    assert manager.balance("E1") == 19


def test_pending_request_does_not_reserve_balance_or_block_another_request():
    manager = LeaveManager()
    start = TODAY + timedelta(days=1)

    pending = manager.apply_leave("E1", start, start + timedelta(days=5), TODAY)
    approved = manager.apply_leave("E1", start, start + timedelta(days=1), TODAY)

    assert pending["status"] == "PENDING_MANAGER_APPROVAL"
    assert approved["status"] == "APPROVED"
    assert manager.balance("E1") == 18
    assert [entry["status"] for entry in manager.history()] == [
        "PENDING_MANAGER_APPROVAL",
        "APPROVED",
    ]


def test_approved_requests_accumulate_and_excess_is_rejected_without_history():
    manager = LeaveManager(annual_entitlement=4)
    start = TODAY + timedelta(days=1)
    manager.apply_leave("E1", start, start + timedelta(days=2), TODAY)

    with pytest.raises(ValueError, match="Insufficient leave balance"):
        manager.apply_leave(
            "E1", start + timedelta(days=3), start + timedelta(days=4), TODAY
        )

    assert manager.balance("E1") == 1
    assert len(manager.history()) == 1


@pytest.mark.parametrize(
    ("employee_id", "start_date", "end_date", "message"),
    [
        ("  ", TODAY + timedelta(days=1), TODAY + timedelta(days=1),
         "Employee ID is required"),
        ("E1", TODAY - timedelta(days=1), TODAY, "Past leave dates are not allowed"),
        ("E1", TODAY + timedelta(days=2), TODAY + timedelta(days=1),
         "End date cannot be before start date"),
    ],
)
def test_invalid_requests_raise_expected_error_without_recording(
    employee_id, start_date, end_date, message
):
    manager = LeaveManager()

    with pytest.raises(ValueError, match=message):
        manager.apply_leave(employee_id, start_date, end_date, TODAY)

    assert manager.history() == []


def test_employee_identifier_is_validated_but_stored_without_normalization():
    manager = LeaveManager()
    start = TODAY + timedelta(days=1)

    result = manager.apply_leave(" E1 ", start, start, TODAY)

    assert result["employee_id"] == " E1 "
    assert manager.balance(" E1 ") == 19
    assert manager.balance("E1") == 20


def test_history_returns_new_list_and_record_copies():
    manager = LeaveManager()
    start = TODAY + timedelta(days=1)
    manager.apply_leave("E1", start, start, TODAY)

    history = manager.history()
    history[0]["status"] = "CHANGED"
    history.clear()

    assert manager.history()[0]["status"] == "APPROVED"
    assert manager.balance("unknown") == 20
