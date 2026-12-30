# Using goxub

This usage guide shows how to run goxub on network identifiers, from a one-off dhcp summary check to a step in a CI job.

```sh
python -m goxub input.net
```

Or from code:

```python
from main import run

status = run(["--report", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |
| `--max N` | stop after N records |
| `--strict` | fail on the first problem instead of collecting all of them |
