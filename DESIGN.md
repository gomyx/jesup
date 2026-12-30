# gecop design notes

These design notes explain why gecop keeps its status sort report sorted, small and free of runtime dependencies.

Goals: status sort for log files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Log rotation can split one event across two files, so the parser treats that case explicitly.
