"""SQLite persistence for employee leave requests."""

import sqlite3
from pathlib import Path
from types import TracebackType

from leave_manager import LeaveRecord


class SqliteLeaveRepository:
    """Persist leave history and approved-day balances in an SQLite database."""

    def __init__(self, database: str | Path) -> None:
        """Open ``database`` and create the request table if needed."""
        self._connection = sqlite3.connect(database)
        self._connection.execute(
            """
            CREATE TABLE IF NOT EXISTS leave_requests (
                request_id INTEGER PRIMARY KEY,
                employee_id TEXT NOT NULL,
                start_date TEXT NOT NULL,
                end_date TEXT NOT NULL,
                days INTEGER NOT NULL CHECK (days > 0),
                status TEXT NOT NULL CHECK (
                    status IN ('APPROVED', 'PENDING_MANAGER_APPROVAL')
                )
            )
            """
        )
        self._connection.commit()

    def record_request(
        self,
        record: LeaveRecord,
        annual_entitlement: int,
    ) -> None:
        """Atomically check remaining entitlement and store the request."""
        with self._connection:
            self._connection.execute("BEGIN IMMEDIATE")
            used = self.approved_days(record["employee_id"])
            if used + record["days"] > annual_entitlement:
                raise ValueError("Insufficient leave balance")
            self._connection.execute(
                """
                INSERT INTO leave_requests
                    (employee_id, start_date, end_date, days, status)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    record["employee_id"],
                    record["start_date"],
                    record["end_date"],
                    record["days"],
                    record["status"],
                ),
            )

    def approved_days(self, employee_id: str) -> int:
        """Return the approved calendar days used by ``employee_id``."""
        row = self._connection.execute(
            """
            SELECT COALESCE(SUM(days), 0)
            FROM leave_requests
            WHERE employee_id = ? AND status = 'APPROVED'
            """,
            (employee_id,),
        ).fetchone()
        return int(row[0])

    def history(self) -> list[LeaveRecord]:
        """Load stored requests in the order they were submitted."""
        rows = self._connection.execute(
            """
            SELECT employee_id, start_date, end_date, days, status
            FROM leave_requests
            ORDER BY request_id
            """
        ).fetchall()
        return [
            {
                "employee_id": row[0],
                "start_date": row[1],
                "end_date": row[2],
                "days": row[3],
                "status": row[4],
            }
            for row in rows
        ]

    def close(self) -> None:
        """Close the database connection."""
        self._connection.close()

    def __enter__(self) -> "SqliteLeaveRepository":
        """Return this repository for use as a context manager."""
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Close the database connection when leaving a context manager."""
        self.close()
