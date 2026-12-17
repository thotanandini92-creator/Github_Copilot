# Python coding conventions

- Preserve existing public behavior unless a task explicitly asks to change it.
- Use Python 3.10+ type hints on public functions and methods.
- Use descriptive `snake_case` names for functions and variables and
  `PascalCase` names for classes.
- Keep validation and business decisions explicit; raise `ValueError` with a
  useful message for invalid business input.
- Extract a private helper when it gives a meaningful business decision or
  validation step a clear name. Avoid helpers that only wrap one trivial line.
- Keep date-dependent logic deterministic by accepting an explicit date in
  tests rather than depending on the machine clock.
- Add focused pytest cases for boundaries, invalid input, and state changes.
- Avoid new runtime dependencies when the standard library is sufficient.
- Keep changes limited to the requested behavior and its directly related tests
  and documentation.
