# weqoz design notes

These design notes explain why weqoz keeps its date score report sorted, small and free of runtime dependencies.

Scope: date score for CSV files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Header names often differ only in case, spaces or punctuation, so the parser treats that case explicitly.
