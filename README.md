# siwev

siwev is a small Python tool for view scan on SQL statements: it reads input, reports what it finds, and exits with a clear status code.

siwev: compact sql utility for view scan (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m siwev input.sql
```

Or from code:

```python
from main import run

status = run(["--strict", "data.sql"])
print(status)
```

Exit status is 0 when every statement passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |
| `--max N` | stop after N statements |

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: identifier quoting differs between dialects (double quotes, backticks, brackets), and NULL comparisons need IS NULL, not =.

## Edge cases it handles

- String literals may contain semicolons.
- Comments can hide parts of a statement from naive splitters.
- A trailing semicolon is optional in some clients and required in others.

## FAQ

**What about very large inputs?**
It streams statements where the format allows, so memory stays roughly flat.

**Does it change my SQL statements?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Small pull requests with a test case are welcome.

## Background

Identifier quoting differs between dialects (double quotes, backticks, brackets). NULL comparisons need IS NULL, not =. String literals may contain semicolons. Comments can hide parts of a statement from naive splitters. A trailing semicolon is optional in some clients and required in others. Keywords are case-insensitive but identifiers may not be.

## Example report

```
siwev: statement 1: fix - identifier quoting differs between dialects (double quotes, 
siwev: statement 2: warn - NULL comparisons need IS NULL, not =
siwev: statement 3: warn - string literals may contain semicolons
siwev: statement 4: warn - comments can hide parts of a statement from naive splitters
siwev: statement 5: ok - a trailing semicolon is optional in some clients and require
siwev: statement 6: ok - keywords are case-insensitive but identifiers may not be
siwev: statement 7: fix - identifier quoting differs between dialects (double quotes, 
siwev: statement 8: ok - NULL comparisons need IS NULL, not =
siwev: statement 9: fix - string literals may contain semicolons
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

The parser never guesses silently; it reports ambiguity. Findings are sorted so output is stable. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
