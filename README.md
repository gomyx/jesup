# pigen

pigen is a small Python tool for vacuum report on SQL statements: it reads input, reports what it finds, and exits with a clear status code.

pigen: compact sql utility for vacuum report (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: identifier quoting differs between dialects (double quotes, backticks, brackets), and keywords are case-insensitive but identifiers may not be.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m pigen input.sql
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
| `--stdin` | read from standard input instead of a file |
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |

## Edge cases it handles

- Comments can hide parts of a statement from naive splitters.
- NULL comparisons need IS NULL, not =.
- String literals may contain semicolons.
- A trailing semicolon is optional in some clients and required in others.

## FAQ

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Identifier quoting differs between dialects (double quotes, backticks, brackets). Keywords are case-insensitive but identifiers may not be. Comments can hide parts of a statement from naive splitters. NULL comparisons need IS NULL, not =. String literals may contain semicolons. A trailing semicolon is optional in some clients and required in others.

## Example report

```
pigen: statement 1: fix - identifier quoting differs between dialects (double quotes, 
pigen: statement 2: fix - keywords are case-insensitive but identifiers may not be
pigen: statement 3: ok - comments can hide parts of a statement from naive splitters
pigen: statement 4: ok - NULL comparisons need IS NULL, not =
pigen: statement 5: warn - string literals may contain semicolons
pigen: statement 6: ok - a trailing semicolon is optional in some clients and require
pigen: statement 7: warn - identifier quoting differs between dialects (double quotes, 
pigen: statement 8: ok - keywords are case-insensitive but identifiers may not be
pigen: statement 9: warn - comments can hide parts of a statement from naive splitters
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. Defaults are strict; flags relax them. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
