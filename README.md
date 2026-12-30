# taxoq

taxoq grew out of a script I kept copying between projects to handle tab trace in text strings.

taxoq: compact text utility for tab trace (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: a similarity ratio needs a stated denominator to be comparable, and the longest common subsequence is quadratic in time without pruning.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m taxoq input.txt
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
| `--max N` | stop after N strings |
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |

## Edge cases it handles

- Case folding is not the same as lowercasing for some scripts.
- Unicode normalization (NFC vs NFD) changes byte-level comparisons.
- Grapheme clusters, not code points, are what users see as characters.
- Whitespace includes more than space and tab in Unicode.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**What about very large inputs?**
It streams strings where the format allows, so memory stays roughly flat.


## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

A similarity ratio needs a stated denominator to be comparable. The longest common subsequence is quadratic in time without pruning. Case folding is not the same as lowercasing for some scripts. Unicode normalization (NFC vs NFD) changes byte-level comparisons. Grapheme clusters, not code points, are what users see as characters. Whitespace includes more than space and tab in Unicode.

## Example report

```
taxoq: string 1: warn - a similarity ratio needs a stated denominator to be comparab
taxoq: string 2: fix - the longest common subsequence is quadratic in time without 
taxoq: string 3: warn - case folding is not the same as lowercasing for some scripts
taxoq: string 4: warn - Unicode normalization (NFC vs NFD) changes byte-level compar
taxoq: string 5: ok - grapheme clusters, not code points, are what users see as ch
taxoq: string 6: warn - whitespace includes more than space and tab in Unicode
taxoq: string 7: ok - a similarity ratio needs a stated denominator to be comparab
taxoq: string 8: fix - the longest common subsequence is quadratic in time without 
taxoq: string 9: ok - case folding is not the same as lowercasing for some scripts
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity. Defaults are strict; flags relax them.

## Changelog

- 0.1.0: first release.
