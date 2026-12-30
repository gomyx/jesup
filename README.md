# cazej

This repository holds cazej, a dependency-free Python helper that makes fts watch on SQL statements predictable.

cazej: compact sql utility for fts watch (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: comments can hide parts of a statement from naive splitters, and identifier quoting differs between dialects (double quotes, backticks, brackets).

## Usage

```sh
python -m cazej input.sql
```

Or from code:

```python
from main import run

status = run(["--report", "data.sql"])
print(status)
```

Exit status is 0 when every statement passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Keywords are case-insensitive but identifiers may not be.
- A trailing semicolon is optional in some clients and required in others.
- NULL comparisons need IS NULL, not =.
- String literals may contain semicolons.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Small pull requests with a test case are welcome.

## Background

Comments can hide parts of a statement from naive splitters. Identifier quoting differs between dialects (double quotes, backticks, brackets). Keywords are case-insensitive but identifiers may not be. A trailing semicolon is optional in some clients and required in others. NULL comparisons need IS NULL, not =. String literals may contain semicolons.

## Example report

```
cazej: statement 1: warn - comments can hide parts of a statement from naive splitters
cazej: statement 2: warn - identifier quoting differs between dialects (double quotes, 
cazej: statement 3: ok - keywords are case-insensitive but identifiers may not be
cazej: statement 4: warn - a trailing semicolon is optional in some clients and require
cazej: statement 5: ok - NULL comparisons need IS NULL, not =
cazej: statement 6: warn - string literals may contain semicolons
cazej: statement 7: warn - comments can hide parts of a statement from naive splitters
cazej: statement 8: fix - identifier quoting differs between dialects (double quotes, 
cazej: statement 9: ok - keywords are case-insensitive but identifiers may not be
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
