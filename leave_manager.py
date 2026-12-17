"""Business rules for employee leave requests."""

from dataclasses import dataclass, field
from datetime import date
from typing import Protocol, TypedDict


class LeaveRecord(TypedDict):
    """Public representation of a recorded leave request."""

    employee_id: str
    start_date: str
    end_date: str
    days: int
    status: str


class LeaveStore(Protocol):
    """Persistence contract used by :class:`LeaveManager`."""

    def record_request(
        self,
        record: LeaveRecord,
        annual_entitlement: int,
    ) -> None:
        """Validate available entitlement and persist one request."""

    def approved_days(self, employee_id: str) -> int:
        """Return the number of approved days used by an employee."""

    def history(self) -> list[LeaveRecord]:
        """Return stored requests in submission order."""


@dataclass
class LeaveManager:
    """Validate leave requests and track approved balances.

    Requests are measured in inclusive calendar days. Supplying a ``store``
    persists requests and balances; without one, state remains in memory.
    """

    annual_entitlement: int = 20
    approval_threshold: int = 5
    _approved_days: dict[str, int] = field(default_factory=dict)
    _history: list[LeaveRecord] = field(default_factory=list)
    store: LeaveStore | None = None

    @staticmethod
    def _validate_request(
        employee_id: str,
        start_date: date,
        end_date: date,
        today: date,
    ) -> None:
        """Reject missing employees, past requests, and reversed date ranges."""
        if not employee_id.strip():
            raise ValueError("Employee ID is required")
        if start_date < today:
            raise ValueError("Past leave dates are not allowed")
        if end_date < start_date:
            raise ValueError("End date cannot be before start date")

    @staticmethod
    def _requested_days(start_date: date, end_date: date) -> int:
        """Count both the first and last calendar day of a request."""
        return (end_date - start_date).days + 1

    def _status_for(self, days: int) -> str:
        """Require manager approval only when days exceed the threshold."""
        if days > self.approval_threshold:
            return "PENDING_MANAGER_APPROVAL"
        return "APPROVED"

    def apply_leave(
        self,
        employee_id: str,
        start_date: date,
        end_date: date,
        today: date | None = None,
    ) -> LeaveRecord:
        """Validate, classify, and record a leave request.

        Pending requests do not reserve entitlement. Both pending and approved
        requests must fit within the employee's remaining annual entitlement.
        """
        today = today or date.today()
        self._validate_request(employee_id, start_date, end_date, today)

        days = self._requested_days(start_date, end_date)
        status = self._status_for(days)

        record: LeaveRecord = {
            "employee_id": employee_id,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "days": days,
            "status": status,
        }
        if self.store is not None:
            self.store.record_request(
                record,
                annual_entitlement=self.annual_entitlement,
            )
        else:
            used = self._approved_days.get(employee_id, 0)
            if used + days > self.annual_entitlement:
                raise ValueError("Insufficient leave balance")
            if status == "APPROVED":
                self._approved_days[employee_id] = used + days
            self._history.append(record)
        return record

    def balance(self, employee_id: str) -> int:
        """Return remaining entitlement without counting pending requests."""
        if self.store is not None:
            used = self.store.approved_days(employee_id)
        else:
            used = self._approved_days.get(employee_id, 0)
        return self.annual_entitlement - used

    def history(self) -> list[LeaveRecord]:
        """Return a defensive copy of requests in submission order."""
        records = self.store.history() if self.store is not None else self._history
        return [record.copy() for record in records]
