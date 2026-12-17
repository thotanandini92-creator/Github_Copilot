from datetime import date, timedelta
import pytest
from leave_manager import LeaveManager


def test_short_leave_is_approved_and_reduces_balance():
    today = date(2026, 1, 1)
    manager = LeaveManager()
    result = manager.apply_leave(
        "E1", today + timedelta(days=1), today + timedelta(days=3), today
    )
    assert result["status"] == "APPROVED"
    assert manager.balance("E1") == 17


def test_long_leave_requires_approval_and_does_not_reduce_balance():
    today = date(2026, 1, 1)
    manager = LeaveManager()
    result = manager.apply_leave(
        "E1", today + timedelta(days=1), today + timedelta(days=7), today
    )
    assert result["status"] == "PENDING_MANAGER_APPROVAL"
    assert manager.balance("E1") == 20


def test_past_date_rejected():
    today = date(2026, 1, 10)
    manager = LeaveManager()
    with pytest.raises(ValueError):
        manager.apply_leave("E1", date(2026, 1, 1), date(2026, 1, 2), today)
