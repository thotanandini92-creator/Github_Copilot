from datetime import date


class FewShotLeaveCalculator:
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
        effective_today = today if today is not None else date.today()
        self._check_request(employee_id, start_date, end_date, effective_today)

        requested_days = (end_date - start_date).days + 1
        approved_days = self._approved_days.get(employee_id, 0)
        if approved_days + requested_days > self.annual_entitlement:
            raise ValueError("Insufficient leave balance")

        status = (
            "APPROVED"
            if requested_days <= self.approval_threshold
            else "PENDING_MANAGER_APPROVAL"
        )
        if status == "APPROVED":
            self._approved_days[employee_id] = approved_days + requested_days

        result = {
            "employee_id": employee_id,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "days": requested_days,
            "status": status,
        }
        self._history.append(result)
        return result

    @staticmethod
    def _check_request(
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

    def balance(self, employee_id: str) -> int:
        return self.annual_entitlement - self._approved_days.get(employee_id, 0)

    def history(self) -> list[dict[str, str | int]]:
        return [entry.copy() for entry in self._history]
