# Test and coverage report

## Test approach

- Unit tests assert externally visible leave outcomes: inclusive day counts,
  approval at the threshold, balance changes, input rejection, and defensive
  history copies.
- The shared acceptance suite checks the three prompting-technique examples
  against the same behavioral contract.
- SQLite integration tests use a temporary on-disk database. They verify
  history and balances after closing and reopening the database, that pending
  requests do not reserve days, and that rejected over-balance requests do not
  leave a persisted record.
- The command-line tests exercise the demo's printed result and its executable
  entry point.

## Coverage gaps and rationale

Coverage is measured with branch tracing:

```shell
python -m pytest --cov=. --cov-branch --cov-report=term-missing --cov-report=xml:docs/coverage.xml
```

Before quality work, the suite had 36 passing tests and 97% overall branch
coverage. All leave-manager branches were covered, but `main.py` had no
coverage: its seven statements and two branches were untested. Because the
demo is the documented first-run path, this was the highest-risk uncovered
application code. A deterministic `main(today=...)` seam and tests for both the
explicit-date and current-date paths were added, along with a script-entry
point test. The requested SQLite behavior also added tests for restart
persistence and transaction rollback.

The final report is `coverage.xml`, generated from the same branch-coverage
run. The final run has 41 passing tests, 100% statement coverage, and 100%
branch coverage (367 statements and 52 branches). Every application module,
including the CLI entry point and SQLite repository, has 100% coverage.
Coverage percentages describe execution, not the quality of assertions; the
behavior checks and mutation exercise are the evidence that these tests
protect the rules.

## Deliberate business-rule mutation

The approval-boundary rule is `days > approval_threshold`. The characterization
test asserts that a request exactly at the threshold is approved.

- Deliberate mutation: changed `>` to `>=` in `_status_for`.
- Evidence: `python -m pytest -q tests/test_leave_manager_characterization.py::test_inclusive_calendar_day_count_and_threshold_boundary`
  failed (1 failed). The assertion showed the five-day request changed from
  expected `APPROVED` to actual `PENDING_MANAGER_APPROVAL`.
- Restoration: restored `>`; the complete suite then passed (41 passed).

This demonstrates that the suite detects a real regression in the approval
boundary rather than merely executing the decision branch.

## API

This application exposes no HTTP endpoints. Its public contract is the
`LeaveManager` Python API and the SQLite repository used by it; no OpenAPI or
other HTTP API specification is applicable.

## Pull request description review

See [PR_DESCRIPTION_REVIEW.md](PR_DESCRIPTION_REVIEW.md) for the generated
draft claims, corrected description, and peer-verification status.
