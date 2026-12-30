# kemic design notes

These design notes explain why kemic keeps its pointer summary report sorted, small and free of runtime dependencies.

Goals: pointer summary for JSON documents, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Duplicate object keys are legal per RFC 8259 but most parsers keep only the last one, so the parser treats that case explicitly.
