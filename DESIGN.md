# qubub design notes

These design notes explain why qubub keeps its sci trace report sorted, small and free of runtime dependencies.

Goals: sci trace for CSV files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Header names often differ only in case, spaces or punctuation, so the parser treats that case explicitly.
