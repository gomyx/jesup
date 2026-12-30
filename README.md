# jobon

jobon grew out of a script I kept copying between projects to handle utf8 lint in CSV files.

jobon: compact csv utility for utf8 lint (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

The tool exists because empty trailing columns change the field count per row. A related trap is that numeric-looking IDs lose leading zeros when opened in spreadsheets.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m jobon input.csv
```

Or from code:

```python
from main import run

status = run(["--report", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--max N` | stop after N rows |
| `--quiet` | print nothing, only set the exit code |

## Edge cases it handles

- Mixed line endings appear when files are concatenated.
- Excel adds a BOM and may use semicolons in some locales.
- Header names often differ only in case, spaces or punctuation.
- RFC 4180 is followed loosely; quoted newlines inside fields are common.

## FAQ

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams rows where the format allows, so memory stays roughly flat.


## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Empty trailing columns change the field count per row. Numeric-looking IDs lose leading zeros when opened in spreadsheets. Mixed line endings appear when files are concatenated. Excel adds a BOM and may use semicolons in some locales. Header names often differ only in case, spaces or punctuation. RFC 4180 is followed loosely; quoted newlines inside fields are common.

## Example report

```
jobon: row 1: warn - empty trailing columns change the field count per row
jobon: row 2: fix - numeric-looking IDs lose leading zeros when opened in spread
jobon: row 3: warn - mixed line endings appear when files are concatenated
jobon: row 4: warn - Excel adds a BOM and may use semicolons in some locales
jobon: row 5: ok - header names often differ only in case, spaces or punctuatio
jobon: row 6: warn - RFC 4180 is followed loosely; quoted newlines inside fields 
jobon: row 7: fix - empty trailing columns change the field count per row
jobon: row 8: warn - numeric-looking IDs lose leading zeros when opened in spread
jobon: row 9: fix - mixed line endings appear when files are concatenated
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Findings are sorted so output is stable. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
