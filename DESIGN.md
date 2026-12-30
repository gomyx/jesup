# xepaj design notes

These design notes explain why xepaj keeps its slow stats report sorted, small and free of runtime dependencies.

Scope: slow stats for log files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- ANSI colour codes end up in files when a TTY is detected wrongly, so the parser treats that case explicitly.
