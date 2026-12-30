# rapes design notes

These design notes explain why rapes keeps its jsonl diff report sorted, small and free of runtime dependencies.

Scope: jsonl diff for log files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Multi-line stack traces break line-oriented tools, so the parser treats that case explicitly.
