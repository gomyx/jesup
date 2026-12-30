# gequc

gequc checks CSV files for ragged audit problems and prints a short, stable report you can diff in CI.

gequc: compact csv utility for ragged audit (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

The tool exists because mixed line endings appear when files are concatenated. A related trap is that header names often differ only in case, spaces or punctuation.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m gequc input.csv
```

Or from code:

```python
from main import run

status = run(["--fix", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N rows |
| `--fix` | write a corrected copy next to the input |

## Edge cases it handles

- Numeric-looking IDs lose leading zeros when opened in spreadsheets.
- RFC 4180 is followed loosely; quoted newlines inside fields are common.
- Excel adds a BOM and may use semicolons in some locales.

## FAQ

**What about very large inputs?**
It streams rows where the format allows, so memory stays roughly flat.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Limitations

It does not try to repair every malformed row; it reports what it cannot handle.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Mixed line endings appear when files are concatenated. Header names often differ only in case, spaces or punctuation. Numeric-looking IDs lose leading zeros when opened in spreadsheets. RFC 4180 is followed loosely; quoted newlines inside fields are common. Excel adds a BOM and may use semicolons in some locales. Empty trailing columns change the field count per row.

## Example report

```
gequc: row 1: fix - mixed line endings appear when files are concatenated
gequc: row 2: fix - header names often differ only in case, spaces or punctuatio
gequc: row 3: fix - numeric-looking IDs lose leading zeros when opened in spread
gequc: row 4: warn - RFC 4180 is followed loosely; quoted newlines inside fields 
gequc: row 5: fix - Excel adds a BOM and may use semicolons in some locales
gequc: row 6: fix - empty trailing columns change the field count per row
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.

## Scope

gequc only handles ragged audit for CSV files. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.
