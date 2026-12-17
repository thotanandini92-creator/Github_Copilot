# Prompting technique scorecard

## Common acceptance rule

All three versions implement the same 20-calendar-day annual entitlement,
inclusive date counting, approval for requests up to five days, pending status
above five days, no deduction for pending requests, cumulative approved-day
limits, date/input validation, explicit test date support, and defensive
history copies. The same parameterized suite in
`tests/test_prompt_techniques.py` runs against all three versions.

## Rubric

Each category is scored from 1 (weak) to 5 (strong):

| Category | What a 5 means |
|---|---|
| Correctness | All shared acceptance cases pass; no policy branch contradicts the written rule. |
| Readability | The main flow and business decisions are easy to follow without unnecessary indirection. |
| Convention compliance | Type hints, naming, error handling, and scope follow `.github/copilot-instructions.md`. |
| Edge-case coverage | Boundaries, invalid dates/input, cumulative state, leap-day counting, and returned-history isolation are covered. |

## Results

| Technique | Correctness | Readability | Conventions | Edge cases | Total / 20 |
|---|---:|---:|---:|---:|---:|
| Zero-shot | 5 | 4 | 5 | 5 | 19 |
| Few-shot | 5 | 4 | 5 | 5 | 19 |
| Decomposition | 5 | 5 | 5 | 5 | 20 |

All three pass every shared acceptance test. Correctness is therefore tied;
there is no evidence here that examples or decomposition are required for this
particular rule to be implemented correctly. The readability scores distinguish
the compact inline zero-shot/few-shot flows (4) from the explicit, named stages
in the decomposed version (5). The other categories are tied based on the
shared test results and a direct review against the documented conventions.

## Recommendation

Default to **decomposition** for this class of stateful business rule when the
task has several interacting decisions, dates, validation, and side effects.
It makes the decision sequence easier to inspect and modify. Use zero-shot for
small, well-bounded rules when speed and brevity matter; use few-shot when
examples clarify subtle input/output expectations. Keep the acceptance tests
constant when comparing prompting approaches: the prompt technique is not a
substitute for a shared test oracle.

## Evidence and limits

The prompts, independently written implementations, and common tests are
provided for a reproducible classroom comparison. The implementations here were
prepared in this workspace; no Copilot Chat transcript or model-generated
before/after sample was captured. The scorecard compares the resulting code and
test evidence, not model latency, token usage, or a blind trial. For an
empirical prompting study, run the prompts in a fresh workspace, save the
unedited outputs, then have reviewers score those outputs using this same rubric.
