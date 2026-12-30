# juvop design notes

These design notes explain why juvop keeps its jitter diff report sorted, small and free of runtime dependencies.

Scope: jitter diff for cron schedules, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Quiet hours spanning midnight need wrap-around logic, so the parser treats that case explicitly.
