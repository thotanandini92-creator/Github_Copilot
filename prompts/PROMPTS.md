# Prompting technique comparison

Use the same business rule and acceptance tests for each implementation. These
are the task prompts used to create the three independent versions.

## Shared business rule

Implement a stateful employee leave calculator with a 20-calendar-day annual
entitlement and a five-day manager-approval threshold. Count both request dates.
Reject blank employee IDs, past start dates, reversed date ranges, and requests
whose duration plus already-approved days exceeds the entitlement. Requests of
up to five days are approved and reduce the balance. Longer requests are pending
and do not reduce it. Pending requests do not reserve days. Preserve request
history, return a copy from `history()`, accept an explicit `today` argument for
deterministic testing, and raise `ValueError` with a useful message for invalid
requests. Return a dictionary containing `employee_id`, ISO-formatted
`start_date`, ISO-formatted `end_date`, inclusive `days`, and `status`.

## Zero-shot prompt

> Implement the shared business rule in a single Python class in
> `prompt_techniques/zero_shot.py`. Use only the Python standard library, add
> type hints, and avoid consulting examples or decomposing the task into a
> plan. Keep the public API consistent with the shared acceptance criteria.

## Few-shot prompt

> Implement the shared business rule in `prompt_techniques/few_shot.py`. Match
> these examples:
>
> - A future request spanning five calendar dates with no prior leave returns
>   `APPROVED` and changes a 20-day balance to 15.
> - A six-calendar-day request returns `PENDING_MANAGER_APPROVAL` and leaves
>   the balance at 20.
> - A request starting before `today` raises `ValueError`.
> - After three approved days, a request that would take approved usage above
>   20 raises `ValueError`.
>
> Also satisfy every shared business rule and acceptance test, including the
> boundary between five and six days.

## Chain-of-thought decomposition prompt

> Implement the shared business rule in `prompt_techniques/chain_of_thought.py`.
> Work through these explicit implementation stages, then provide only the
> concise implementation and a short decision summary:
>
> 1. Validate employee ID and dates in a stable order.
> 2. Count inclusive calendar days.
> 3. Check entitlement against approved usage (pending usage is not reserved).
> 4. Choose automatic approval versus manager approval.
> 5. Update approved balance only for automatic approvals and append history.
> 6. Check that the public result shape and errors meet the shared acceptance
>    criteria.
>
> Keep these decisions in small, named helpers and add type hints.

The implementations are compared by the same pytest cases in
`tests/test_prompt_techniques.py`; do not tailor acceptance criteria per
technique.
