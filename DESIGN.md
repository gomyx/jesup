# xigeb design notes

These design notes explain why xigeb keeps its quiet count report sorted, small and free of runtime dependencies.

Goals: quiet count for cron schedules, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Some implementations accept seconds as a sixth field and others reject it, so the parser treats that case explicitly.
