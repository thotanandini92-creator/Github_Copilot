# Custom-instructions effect demonstration

The repository instruction file is
`.github/copilot-instructions.md`. Its guidance includes preserving behavior,
typing public APIs, isolating meaningful business decisions, deterministic date
testing, and checking edge cases.

## Before: without the repository guidance

An unconstrained response to “extract the approval decision” could leave the
threshold expression embedded in the large request method:

```python
status = "PENDING_MANAGER_APPROVAL" if days > self.approval_threshold else "APPROVED"
```

This is a plausible one-line implementation, but it does not expose a named
decision point or show how a refactor should preserve the existing threshold.

## After: aligned with the repository guidance

The refactored legacy module and the decomposition implementation use an
explicit, typed decision helper:

```python
def _status_for(self, days: int) -> str:
    if days > self.approval_threshold:
        return "PENDING_MANAGER_APPROVAL"
    return "APPROVED"
```

The boundary remains `>` (not `>=`), matching the characterization test that a
request exactly at the threshold is automatically approved. The tests inject
`today` rather than depending on the system clock.

This is a **static source-level demonstration** that maps specific written
conventions to code and tests. It is not a captured Copilot A/B generation
transcript: Copilot was not invoked in this workspace, so the snippets should
not be interpreted as measured model output. To reproduce an actual output
comparison, submit the same refactor request once without and once with the
instruction file, save both raw responses, and compare them against the rubric
and characterization tests.
