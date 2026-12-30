# weqoz

This repository holds weqoz, a dependency-free Python helper that makes date score on CSV files predictable.

weqoz: compact csv utility for date score (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, Excel adds a BOM and may use semicolons in some locales. Second, numeric-looking IDs lose leading zeros when opened in spreadsheets.

## Usage

```sh
python -m weqoz input.csv
```

Or from code:

```python
from main import run

status = run(["--fix", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Empty trailing columns change the field count per row.
- Mixed line endings appear when files are concatenated.
- RFC 4180 is followed loosely; quoted newlines inside fields are common.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N rows |
| `--quiet` | print nothing, only set the exit code |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Excel adds a BOM and may use semicolons in some locales. Numeric-looking IDs lose leading zeros when opened in spreadsheets. Empty trailing columns change the field count per row. Mixed line endings appear when files are concatenated. RFC 4180 is followed loosely; quoted newlines inside fields are common. Header names often differ only in case, spaces or punctuation.

## Example report

```
weqoz: row 1: fix - Excel adds a BOM and may use semicolons in some locales
weqoz: row 2: warn - numeric-looking IDs lose leading zeros when opened in spread
weqoz: row 3: warn - empty trailing columns change the field count per row
weqoz: row 4: ok - mixed line endings appear when files are concatenated
weqoz: row 5: fix - RFC 4180 is followed loosely; quoted newlines inside fields 
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.

## Scope

weqoz only handles date score for CSV files. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.

## Status

The project is young but used daily. Each release is listed on the releases page with notes, and the changelog file mirrors those notes.

## Support

Open an issue with the smallest row that shows the problem, the exact command you ran and the output you expected. Reports with a failing input are fixed first.
