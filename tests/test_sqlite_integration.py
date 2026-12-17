from datetime import date, timedelta

import pytest

from leave_manager import LeaveManager
from sqlite_repository import SqliteLeaveRepository


TODAY = date(2026, 1, 1)


def test_leave_history_and_balance_survive_database_reopen(tmp_path):
    database = tmp_path / "leave.sqlite3"
    start = TODAY + timedelta(days=1)

    with SqliteLeaveRepository(database) as store:
        manager = LeaveManager(store=store)
        approved = manager.apply_leave("E1", start, start + timedelta(days=1), TODAY)
        pending = manager.apply_leave("E1", start, start + timedelta(days=5), TODAY)

        assert approved["status"] == "APPROVED"
        assert pending["status"] == "PENDING_MANAGER_APPROVAL"
        assert manager.balance("E1") == 18

    with SqliteLeaveRepository(database) as store:
        manager = LeaveManager(store=store)

        assert manager.balance("E1") == 18
        assert manager.history() == [approved, pending]
        assert manager.balance("unknown") == 20


def test_rejected_application_rolls_back_without_changing_database(tmp_path):
    database = tmp_path / "leave.sqlite3"
    start = TODAY + timedelta(days=1)

    with SqliteLeaveRepository(database) as store:
        manager = LeaveManager(annual_entitlement=3, store=store)
        accepted = manager.apply_leave("E1", start, start + timedelta(days=1), TODAY)

        with pytest.raises(ValueError, match="Insufficient leave balance"):
            manager.apply_leave(
                "E1", start + timedelta(days=2), start + timedelta(days=3), TODAY
            )

        assert manager.balance("E1") == 1
        assert manager.history() == [accepted]
