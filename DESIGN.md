# cazej design notes

These design notes explain why cazej keeps its fts watch report sorted, small and free of runtime dependencies.

Scope: fts watch for SQL statements, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- String literals may contain semicolons, so the parser treats that case explicitly.
