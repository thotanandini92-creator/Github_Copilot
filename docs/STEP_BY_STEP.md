# Assignment 07 — Employee Leave Management System

## Objective
Build a leave management application using zero-shot, few-shot, structured
prompting, context and iterative refinement.

## Steps
1. Open this folder in VS Code and install the requirements.
2. Read the assignment prompts.
3. Submit Prompt 1 and record Copilot's assumptions.
4. Submit Prompt 2 and compare the output.
5. Before coding, submit Prompt 3 and resolve ambiguities.
6. Implement the agreed requirements.
7. Add tests for entitlement boundary, past dates, invalid date ranges, pending
   approval and repeated applications.
8. Run:
   ```bash
   python main.py
   python -m pytest -q
   ```

## Important ambiguity for learners
The supplied reference uses calendar days as a simplification. The written
business requirement says working days. Learners should identify this mismatch
and improve the reference using an explicit working-day calendar and holiday
policy. The sample is a starting point, not a complete business solution.

## Prompt comparison and behavior-preserving refactor
This lab's comparison uses the supplied module's explicit calendar-day rule so
that all three prompting techniques can be tested against one fixed contract.
Do not silently change this legacy rule during the refactor; a working-day
policy is a separate behavior change.

1. Run the supplied tests from this folder.
2. Add and run characterization tests for observable legacy behavior.
3. Commit the passing characterization tests before editing `leave_manager.py`.
4. Make one small refactoring step at a time; run `python -m pytest -q tests`
   and commit only after the suite passes.
5. Run the shared test suite against all three implementations and review the
   scorecard and custom-instructions evidence.

## Recorded verification

The test suite was run from this assignment folder before each refactor commit:

| Commit | Change | Result before commit |
|---|---|---:|
| `b7bac84` | Add legacy characterization tests before refactoring | 12 passed |
| `0d3780c` | Extract inclusive day counting | 12 passed |
| `c16f30a` | Extract request validation | 12 passed |
| `301390b` | Extract approval-status selection | 12 passed |
| `9b3dc6e` | Add three implementations, common acceptance tests, instructions, and comparison docs | 36 passed |

## Deliverable
Submit source code, tests, final prompts, assumptions, the comparison scorecard,
and the Git history showing the passing-test/refactor sequence.

## Quality verification

For the current test suite, SQLite integration checks, and coverage rationale,
follow the [project README](../README.md) from a clean checkout and see
[COVERAGE.md](COVERAGE.md). The project has no HTTP endpoints; its persistent
integration uses the Python standard library's SQLite support.
