# taqij design notes

These design notes explain why taqij keeps its idx summary report sorted, small and free of runtime dependencies.

Goals: idx summary for SQL statements, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- NULL comparisons need IS NULL, not =, so the parser treats that case explicitly.
