# nexap

nexap grew out of a script I kept copying between projects to handle view trace in SQL statements.

nexap: compact sql utility for view trace (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m nexap input.sql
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
| `--strict` | fail on the first problem instead of collecting all of them |
| `--stdin` | read from standard input instead of a file |
| `--report json` | print findings as one JSON object per line |

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: NULL comparisons need IS NULL, not =, and comments can hide parts of a statement from naive splitters.

## Edge cases it handles

- A trailing semicolon is optional in some clients and required in others.
- Keywords are case-insensitive but identifiers may not be.
- String literals may contain semicolons.
- Identifier quoting differs between dialects (double quotes, backticks, brackets).

## FAQ

**Does it change my SQL statements?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

NULL comparisons need IS NULL, not =. Comments can hide parts of a statement from naive splitters. A trailing semicolon is optional in some clients and required in others. Keywords are case-insensitive but identifiers may not be. String literals may contain semicolons. Identifier quoting differs between dialects (double quotes, backticks, brackets).

## Example report

```
nexap: statement 1: fix - NULL comparisons need IS NULL, not =
nexap: statement 2: ok - comments can hide parts of a statement from naive splitters
nexap: statement 3: warn - a trailing semicolon is optional in some clients and require
nexap: statement 4: fix - keywords are case-insensitive but identifiers may not be
nexap: statement 5: fix - string literals may contain semicolons
nexap: statement 6: fix - identifier quoting differs between dialects (double quotes, 
nexap: statement 7: ok - NULL comparisons need IS NULL, not =
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
