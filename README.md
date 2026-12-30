# jimog

jimog checks text strings for sentence diff problems and prints a short, stable report you can diff in CI.

jimog: compact text utility for sentence diff (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: case folding is not the same as lowercasing for some scripts, and grapheme clusters, not code points, are what users see as characters.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m jimog input.txt
```

Or from code:

```python
from main import run

status = run(["--fix", "data.text"])
print(status)
```

Exit status is 0 when every string passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N strings |

## Edge cases it handles

- The longest common subsequence is quadratic in time without pruning.
- A similarity ratio needs a stated denominator to be comparable.
- Whitespace includes more than space and tab in Unicode.
- Unicode normalization (NFC vs NFD) changes byte-level comparisons.

## FAQ

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**What about very large inputs?**
It streams strings where the format allows, so memory stays roughly flat.


## Limitations

It does not try to repair every malformed string; it reports what it cannot handle.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Case folding is not the same as lowercasing for some scripts. Grapheme clusters, not code points, are what users see as characters. The longest common subsequence is quadratic in time without pruning. A similarity ratio needs a stated denominator to be comparable. Whitespace includes more than space and tab in Unicode. Unicode normalization (NFC vs NFD) changes byte-level comparisons.

## Example report

```
jimog: string 1: fix - case folding is not the same as lowercasing for some scripts
jimog: string 2: ok - grapheme clusters, not code points, are what users see as ch
jimog: string 3: ok - the longest common subsequence is quadratic in time without 
jimog: string 4: warn - a similarity ratio needs a stated denominator to be comparab
jimog: string 5: warn - whitespace includes more than space and tab in Unicode
jimog: string 6: warn - Unicode normalization (NFC vs NFD) changes byte-level compar
jimog: string 7: fix - case folding is not the same as lowercasing for some scripts
jimog: string 8: fix - grapheme clusters, not code points, are what users see as ch
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
