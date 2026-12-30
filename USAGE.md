# Using paxat

This usage guide shows how to run paxat on text strings, from a one-off grapheme trace check to a step in a CI job.

```sh
python -m paxat input.txt
```

Or from code:

```python
from main import run

status = run(["--fix", "data.text"])
print(status)
```

Exit status is 0 when every string passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--max N` | stop after N strings |
| `--fix` | write a corrected copy next to the input |
