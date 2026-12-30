# quzeh design notes

These design notes explain why quzeh keeps its lcs sort report sorted, small and free of runtime dependencies.

Scope: lcs sort for text strings, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Case folding is not the same as lowercasing for some scripts, so the parser treats that case explicitly.
