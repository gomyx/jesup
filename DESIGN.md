# codec design notes

These design notes explain why codec keeps its entropy scan report sorted, small and free of runtime dependencies.

Goals: entropy scan for text strings, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- A similarity ratio needs a stated denominator to be comparable, so the parser treats that case explicitly.
