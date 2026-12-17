from datetime import date


class DecomposedLeaveCalculator:
    def __init__(
        self, annual_entitlement: int = 20, approval_threshold: int = 5
    ) -> None:
        self.annual_entitlement = annual_entitlement
        self.approval_threshold = approval_threshold
        self._approved_days: dict[str, int] = {}
        self._history: list[dict[str, str | int]] = []

    def apply_leave(
        self,
        employee_id: str,
        start_date: date,
        end_date: date,
        today: date | None = None,
    ) -> dict[str, str | int]:
        self._validate_request(
            employee_id, start_date, end_date, today or date.today()
        )
        requested_days = self._count_inclusive_days(start_date, end_date)
        self._ensure_balance(employee_id, requested_days)
        status = self._determine_status(requested_days)
        return self._record_request(
            employee_id, start_date, end_date, requested_days, status
        )

    @staticmethod
    def _validate_request(
        employee_id: str,
        start_date: date,
        end_date: date,
        today: date,
    ) -> None:
        if not employee_id.strip():
            raise ValueError("Employee ID is required")
        if start_date < today:
            raise ValueError("Past leave dates are not allowed")
        if end_date < start_date:
            raise ValueError("End date cannot be before start date")

    @staticmethod
    def _count_inclusive_days(start_date: date, end_date: date) -> int:
        return (end_date - start_date).days + 1

    def _ensure_balance(self, employee_id: str, requested_days: int) -> None:
        approved_days = self._approved_days.get(employee_id, 0)
        if approved_days + requested_days > self.annual_entitlement:
            raise ValueError("Insufficient leave balance")

    def _determine_status(self, requested_days: int) -> str:
        if requested_days > self.approval_threshold:
            return "PENDING_MANAGER_APPROVAL"
        return "APPROVED"

    def _record_request(
        self,
        employee_id: str,
        start_date: date,
        end_date: date,
        requested_days: int,
        status: str,
    ) -> dict[str, str | int]:
        if status == "APPROVED":
            self._approved_days[employee_id] = (
                self._approved_days.get(employee_id, 0) + requested_days
            )

        record: dict[str, str | int] = {
            "employee_id": employee_id,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "days": requested_days,
            "status": status,
        }
        self._history.append(record)
        return record

    def balance(self, employee_id: str) -> int:
        return self.annual_entitlement - self._approved_days.get(employee_id, 0)

    def history(self) -> list[dict[str, str | int]]:
        return [record.copy() for record in self._history]
