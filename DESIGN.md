# cemoj design notes

These design notes explain why cemoj keeps its smart report report sorted, small and free of runtime dependencies.

Goals: smart report for text strings, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Whitespace includes more than space and tab in Unicode, so the parser treats that case explicitly.
