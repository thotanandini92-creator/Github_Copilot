"""Command-line demonstration of the leave manager."""

from datetime import date, timedelta

from leave_manager import LeaveManager


def main(today: date | None = None) -> int:
    """Run the short leave-request example and print its remaining balance."""
    today = today or date.today()
    manager = LeaveManager()
    result = manager.apply_leave(
        "EMP001",
        today + timedelta(days=2),
        today + timedelta(days=4),
        today,
    )
    print(result)
    print("Remaining balance:", manager.balance("EMP001"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
