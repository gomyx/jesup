# miquw design notes

These design notes explain why miquw keeps its latency count report sorted, small and free of runtime dependencies.

Scope: latency count for log files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Trace IDs may be hex, UUIDs or base64 depending on the tracer, so the parser treats that case explicitly.
