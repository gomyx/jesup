# hojib design notes

These design notes explain why hojib keeps its ansi diff report sorted, small and free of runtime dependencies.

Goals: ansi diff for log files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Trace IDs may be hex, UUIDs or base64 depending on the tracer, so the parser treats that case explicitly.
