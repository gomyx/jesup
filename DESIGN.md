# kaquc design notes

These design notes explain why kaquc keeps its anchor audit report sorted, small and free of runtime dependencies.

Scope: anchor audit for Markdown files, nothing else.

- Deterministic output: findings are sorted before printing.
- No network access and no dependencies.
- Fenced code blocks can use backticks or tildes, and the fence length matters, so the parser treats that case explicitly.
