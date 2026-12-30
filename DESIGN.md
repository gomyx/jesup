# qavaf design notes

These design notes explain why qavaf keeps its fnv1a lint report sorted, small and free of runtime dependencies.

Goals: fnv1a lint for checksums and digests, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Line-ending conversion changes the hash of a text file, so the parser treats that case explicitly.
