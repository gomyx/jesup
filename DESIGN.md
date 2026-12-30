# vunuh design notes

These design notes explain why vunuh keeps its analyze sort report sorted, small and free of runtime dependencies.

Scope: analyze sort for SQL statements, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Keywords are case-insensitive but identifiers may not be, so the parser treats that case explicitly.
