# Assignment — Employee Leave Management

## Prompt 1 — Zero-shot
Create a Python employee leave management application. Each employee has 20
annual leave days. Reject applications beyond available balance and past dates.
Applications exceeding five consecutive working days require manager approval.
Maintain leave history. Use clean modular code and pytest tests.

## Prompt 2 — Few-shot
Examples:
- 2-day future leave with sufficient balance → APPROVED
- 6-day future leave → PENDING_MANAGER_APPROVAL
- Past-dated leave → REJECTED
- Request exceeding available balance → REJECTED
Implement the behaviour and add tests.

## Prompt 3 — Clarify ambiguity
Before implementing, identify ambiguities such as calendar days versus working
days, public holidays, approval state transitions, pending leave balance holds,
cancellation, half days and concurrent applications. Ask for decisions rather
than silently assuming.

## Prompt 4 — Refinement
Implement the agreed decisions, add boundary tests and verify balance calculations.
Do not count pending applications as approved unless the business rule says so.
