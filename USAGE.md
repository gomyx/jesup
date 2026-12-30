# Using lorih

This usage guide shows how to run lorih on CSV files, from a one-off ragged fix check to a step in a CI job.

```sh
python -m lorih input.csv
```

Or from code:

```python
from main import run

status = run(["--report", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--fix` | write a corrected copy next to the input |
| `--max N` | stop after N rows |
| `--quiet` | print nothing, only set the exit code |
| `--stdin` | read from standard input instead of a file |
