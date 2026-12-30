# hujuc design notes

These design notes explain why hujuc keeps its skew report report sorted, small and free of runtime dependencies.

Goals: skew report for cron schedules, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Time zones must be explicit or the host clock decides, so the parser treats that case explicitly.
