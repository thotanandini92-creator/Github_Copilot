from datetime import date, timedelta

import pytest

from prompt_techniques.chain_of_thought import DecomposedLeaveCalculator
from prompt_techniques.few_shot import FewShotLeaveCalculator
from prompt_techniques.zero_shot import ZeroShotLeaveCalculator


IMPLEMENTATIONS = [
    ZeroShotLeaveCalculator,
    FewShotLeaveCalculator,
    DecomposedLeaveCalculator,
]
TODAY = date(2026, 1, 1)


@pytest.fixture(params=IMPLEMENTATIONS, ids=["zero-shot", "few-shot", "decomposed"])
def calculator(request):
    return request.param()


def test_short_leave_is_approved_and_deducted(calculator):
    result = calculator.apply_leave(
        "E1", TODAY + timedelta(days=1), TODAY + timedelta(days=5), TODAY
    )

    assert result == {
        "employee_id": "E1",
        "start_date": "2026-01-02",
        "end_date": "2026-01-06",
        "days": 5,
        "status": "APPROVED",
    }
    assert calculator.balance("E1") == 15


def test_leave_over_approval_threshold_is_pending_and_not_deducted(calculator):
    result = calculator.apply_leave(
        "E1", TODAY + timedelta(days=1), TODAY + timedelta(days=6), TODAY
    )

    assert result["days"] == 6
    assert result["status"] == "PENDING_MANAGER_APPROVAL"
    assert calculator.balance("E1") == 20


def test_calendar_days_include_both_endpoints_and_leap_day(calculator):
    result = calculator.apply_leave(
        "E1", date(2024, 2, 28), date(2024, 3, 1), date(2024, 2, 1)
    )

    assert result["days"] == 3


def test_approved_requests_accumulate_and_cannot_exceed_entitlement(calculator):
    calculator.apply_leave(
        "E1", TODAY + timedelta(days=1), TODAY + timedelta(days=3), TODAY
    )

    with pytest.raises(ValueError, match="Insufficient leave balance"):
        calculator.apply_leave(
            "E1", TODAY + timedelta(days=4), TODAY + timedelta(days=21), TODAY
        )

    assert calculator.balance("E1") == 17
    assert len(calculator.history()) == 1


@pytest.mark.parametrize(
    ("employee_id", "start_date", "end_date", "message"),
    [
        (" ", TODAY + timedelta(days=1), TODAY + timedelta(days=1),
         "Employee ID is required"),
        ("E1", TODAY - timedelta(days=1), TODAY, "Past leave dates are not allowed"),
        ("E1", TODAY + timedelta(days=2), TODAY + timedelta(days=1),
         "End date cannot be before start date"),
    ],
)
def test_invalid_requests_are_rejected_without_state_change(
    calculator, employee_id, start_date, end_date, message
):
    with pytest.raises(ValueError, match=message):
        calculator.apply_leave(employee_id, start_date, end_date, TODAY)

    assert calculator.history() == []
    assert calculator.balance("E1") == 20


def test_history_returns_copies(calculator):
    start = TODAY + timedelta(days=1)
    calculator.apply_leave("E1", start, start, TODAY)

    history = calculator.history()
    history[0]["status"] = "CHANGED"

    assert calculator.history()[0]["status"] == "APPROVED"
