# Using gequc

This usage guide shows how to run gequc on CSV files, from a one-off ragged audit check to a step in a CI job.

```sh
python -m gequc input.csv
```

Or from code:

```python
from main import run

status = run(["--fix", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N rows |
| `--fix` | write a corrected copy next to the input |
