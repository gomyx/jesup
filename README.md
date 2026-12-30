# qubub

qubub is a small Python tool for sci trace on CSV files: it reads input, reports what it finds, and exits with a clear status code.

qubub: compact csv utility for sci trace (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, numeric-looking IDs lose leading zeros when opened in spreadsheets. Second, RFC 4180 is followed loosely; quoted newlines inside fields are common.

## Usage

```sh
python -m qubub input.csv
```

Or from code:

```python
from main import run

status = run(["--fix", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Excel adds a BOM and may use semicolons in some locales.
- Empty trailing columns change the field count per row.
- Mixed line endings appear when files are concatenated.
- Header names often differ only in case, spaces or punctuation.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N rows |
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |

## Limitations

It does not try to repair every malformed row; it reports what it cannot handle.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Numeric-looking IDs lose leading zeros when opened in spreadsheets. RFC 4180 is followed loosely; quoted newlines inside fields are common. Excel adds a BOM and may use semicolons in some locales. Empty trailing columns change the field count per row. Mixed line endings appear when files are concatenated. Header names often differ only in case, spaces or punctuation.

## Example report

```
qubub: row 1: fix - numeric-looking IDs lose leading zeros when opened in spread
qubub: row 2: ok - RFC 4180 is followed loosely; quoted newlines inside fields 
qubub: row 3: ok - Excel adds a BOM and may use semicolons in some locales
qubub: row 4: warn - empty trailing columns change the field count per row
qubub: row 5: ok - mixed line endings appear when files are concatenated
qubub: row 6: warn - header names often differ only in case, spaces or punctuatio
qubub: row 7: ok - numeric-looking IDs lose leading zeros when opened in spread
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
