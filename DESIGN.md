# fowiv design notes

These design notes explain why fowiv keeps its fnv1a stats report sorted, small and free of runtime dependencies.

Scope: fnv1a stats for checksums and digests, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Truncated digests are common in UIs but weaker, so the parser treats that case explicitly.
