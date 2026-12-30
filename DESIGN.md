# deqir design notes

These design notes explain why deqir keeps its missed summary report sorted, small and free of runtime dependencies.

Goals: missed summary for cron schedules, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- @reboot and other macros are not portable across schedulers, so the parser treats that case explicitly.
