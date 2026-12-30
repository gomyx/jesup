# cemoj

This repository holds cemoj, a dependency-free Python helper that makes smart report on text strings predictable.

cemoj: compact text utility for smart report (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m cemoj input.txt
```

Or from code:

```python
from main import run

status = run(["--report", "data.text"])
print(status)
```

Exit status is 0 when every string passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--report json` | print findings as one JSON object per line |
| `--max N` | stop after N strings |

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: case folding is not the same as lowercasing for some scripts, and grapheme clusters, not code points, are what users see as characters.

## Edge cases it handles

- A similarity ratio needs a stated denominator to be comparable.
- Unicode normalization (NFC vs NFD) changes byte-level comparisons.
- The longest common subsequence is quadratic in time without pruning.
- Whitespace includes more than space and tab in Unicode.

## FAQ

**Does it change my text strings?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Case folding is not the same as lowercasing for some scripts. Grapheme clusters, not code points, are what users see as characters. A similarity ratio needs a stated denominator to be comparable. Unicode normalization (NFC vs NFD) changes byte-level comparisons. The longest common subsequence is quadratic in time without pruning. Whitespace includes more than space and tab in Unicode.

## Example report

```
cemoj: string 1: fix - case folding is not the same as lowercasing for some scripts
cemoj: string 2: ok - grapheme clusters, not code points, are what users see as ch
cemoj: string 3: ok - a similarity ratio needs a stated denominator to be comparab
cemoj: string 4: fix - Unicode normalization (NFC vs NFD) changes byte-level compar
cemoj: string 5: ok - the longest common subsequence is quadratic in time without 
cemoj: string 6: ok - whitespace includes more than space and tab in Unicode
cemoj: string 7: warn - case folding is not the same as lowercasing for some scripts
cemoj: string 8: ok - grapheme clusters, not code points, are what users see as ch
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Errors go to stderr and findings to stdout. Findings are sorted so output is stable.

## Changelog

- 0.1.0: first release.
