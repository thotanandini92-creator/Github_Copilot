# Employee Leave Management

A small Python application for validating employee leave requests, applying
approval thresholds, and tracking annual leave balances. It can run with
in-memory state or persist requests in a local SQLite database. No server,
container runtime, or third-party database is required.

## Requirements

- Python 3.10 or newer
- pip

## Quickstart

Run these commands from the project folder.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m pytest --cov=. --cov-branch --cov-report=term-missing --cov-report=xml:docs/coverage.xml
```

### macOS or Linux

```shell
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
python -m pytest -q
python -m pytest --cov=. --cov-branch --cov-report=term-missing --cov-report=xml:docs/coverage.xml
```

The demo prints one approved request and a remaining balance of 17 days. The
dates are calculated relative to the day the command runs. The test suite uses
fixed dates so its results do not depend on the machine clock.

## Business rules

- Leave is counted as inclusive calendar days, including weekends and
  holidays. This is the existing training rule; working-day calendars are not
  implemented.
- Requests are approved automatically when they are at or below the
  five-calendar-day threshold. Longer requests require manager approval.
- Past dates, reversed date ranges, blank employee IDs, and requests exceeding
  the remaining annual entitlement are rejected with `ValueError`.
- Pending requests are recorded but do not reduce the balance. They must still
  fit within the employee's remaining entitlement when submitted.
- The default annual entitlement is 20 days. A request can supply an explicit
  `today` date for deterministic use and testing.

## Persisting requests with SQLite

SQLite is included with Python. Use `SqliteLeaveRepository` as the manager's
store to preserve requests and approved balances across process restarts:

```python
from datetime import date, timedelta

from leave_manager import LeaveManager
from sqlite_repository import SqliteLeaveRepository

today = date.today()
with SqliteLeaveRepository("leave.sqlite3") as store:
    manager = LeaveManager(store=store)
    request = manager.apply_leave(
        "EMP001",
        today + timedelta(days=1),
        today + timedelta(days=3),
        today,
    )
    print(request)
    print("Remaining balance:", manager.balance("EMP001"))
```

The repository creates its table on first use and serializes entitlement
checks and request inserts in a SQLite transaction. Keep the database file
private because it contains employee identifiers and leave dates.

## Project layout

- `leave_manager.py` — request validation, approval policy, and balances.
- `sqlite_repository.py` — SQLite-backed request history and balance queries.
- `main.py` — runnable in-memory demonstration.
- `tests/` — unit, command-line, shared acceptance, and SQLite integration
  tests.
- `docs/` — assignment instructions, coverage rationale, and prompt-comparison
  material.

There is no HTTP service or network API in this project, so an HTTP API
specification does not apply. The Python methods and SQLite persistence
contract are documented in their modules and in the example above.

## Peer quickstart verification

The commands above are the quickstart to verify on a clean checkout. Before
marking this section complete, ask another participant to follow the Windows
or macOS/Linux steps from start to finish and record any issues and their
resolution in the PR or review notes. Peer verification is **pending** until
that independent run has been recorded.

## Further reading

- [Step-by-step assignment guide](docs/STEP_BY_STEP.md)
- [Coverage report and gap-closure rationale](docs/COVERAGE.md)
- [Prompting technique scorecard](docs/PROMPTING_SCORECARD.md)
