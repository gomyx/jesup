# velud design notes

These design notes explain why velud keeps its export watch report sorted, small and free of runtime dependencies.

Goals: export watch for environment files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Duplicate keys silently override earlier ones, so the parser treats that case explicitly.
