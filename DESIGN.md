# zesoh design notes

These design notes explain why zesoh keeps its sha256 fix report sorted, small and free of runtime dependencies.

Goals: sha256 fix for checksums and digests, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Hex digests may be upper or lower case for the same value, so the parser treats that case explicitly.
