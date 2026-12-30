# nosum design notes

These design notes explain why nosum keeps its jitter watch report sorted, small and free of runtime dependencies.

Goals: jitter watch for cron schedules, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- @reboot and other macros are not portable across schedulers, so the parser treats that case explicitly.
