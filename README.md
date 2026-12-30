# taqij

This repository holds taqij, a dependency-free Python helper that makes idx summary on SQL statements predictable.

taqij: compact sql utility for idx summary (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, keywords are case-insensitive but identifiers may not be. Second, comments can hide parts of a statement from naive splitters.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m taqij input.sql
```

Or from code:

```python
from main import run

status = run(["--fix", "data.sql"])
print(status)
```

Exit status is 0 when every statement passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |

## Edge cases it handles

- String literals may contain semicolons.
- Identifier quoting differs between dialects (double quotes, backticks, brackets).
- A trailing semicolon is optional in some clients and required in others.
- NULL comparisons need IS NULL, not =.

## FAQ

**What about very large inputs?**
It streams statements where the format allows, so memory stays roughly flat.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Does it change my SQL statements?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.


## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Small pull requests with a test case are welcome.

## Background

Keywords are case-insensitive but identifiers may not be. Comments can hide parts of a statement from naive splitters. String literals may contain semicolons. Identifier quoting differs between dialects (double quotes, backticks, brackets). A trailing semicolon is optional in some clients and required in others. NULL comparisons need IS NULL, not =.

## Example report

```
taqij: statement 1: fix - keywords are case-insensitive but identifiers may not be
taqij: statement 2: ok - comments can hide parts of a statement from naive splitters
taqij: statement 3: ok - string literals may contain semicolons
taqij: statement 4: warn - identifier quoting differs between dialects (double quotes, 
taqij: statement 5: warn - a trailing semicolon is optional in some clients and require
taqij: statement 6: fix - NULL comparisons need IS NULL, not =
taqij: statement 7: warn - keywords are case-insensitive but identifiers may not be
taqij: statement 8: warn - comments can hide parts of a statement from naive splitters
taqij: statement 9: fix - string literals may contain semicolons
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Findings are sorted so output is stable. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
