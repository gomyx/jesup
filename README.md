# bubol

This repository holds bubol, a dependency-free Python helper that makes explain fix on SQL statements predictable.

bubol: compact sql utility for explain fix (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: identifier quoting differs between dialects (double quotes, backticks, brackets), and NULL comparisons need IS NULL, not =.

## Usage

```sh
python -m bubol input.sql
```

Or from code:

```python
from main import run

status = run(["--fix", "data.sql"])
print(status)
```

Exit status is 0 when every statement passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Comments can hide parts of a statement from naive splitters.
- Keywords are case-insensitive but identifiers may not be.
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
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |

## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Small pull requests with a test case are welcome.

## Background

Identifier quoting differs between dialects (double quotes, backticks, brackets). NULL comparisons need IS NULL, not =. Comments can hide parts of a statement from naive splitters. Keywords are case-insensitive but identifiers may not be. String literals may contain semicolons. A trailing semicolon is optional in some clients and required in others.

## Example report

```
bubol: statement 1: fix - identifier quoting differs between dialects (double quotes, 
bubol: statement 2: warn - NULL comparisons need IS NULL, not =
bubol: statement 3: warn - comments can hide parts of a statement from naive splitters
bubol: statement 4: ok - keywords are case-insensitive but identifiers may not be
bubol: statement 5: fix - string literals may contain semicolons
bubol: statement 6: fix - a trailing semicolon is optional in some clients and require
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.

## Scope

bubol only handles explain fix for SQL statements. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.

## Status

The project is young but used daily. Each release is listed on the releases page with notes, and the changelog file mirrors those notes.
