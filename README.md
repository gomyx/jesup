# suqix

suqix grew out of a script I kept copying between projects to handle spf trace in network identifiers.

suqix: compact net utility for spf trace (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
python -m suqix input.net
```

Or from code:

```python
from main import run

status = run(["--report", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: leading zeros in dotted IPv4 are octal to some libraries, and 4-byte ASNs can be written as plain integers or in asdot notation.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Edge cases it handles

- CIDR blocks with host bits set are accepted by some tools and rejected by others.
- Private and reserved ranges change slowly but do change (RFC 6890 and successors).
- Zone identifiers such as %eth0 are part of link-local IPv6 text.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--max N` | stop after N records |
| `--stdin` | read from standard input instead of a file |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## FAQ

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**What about very large inputs?**
It streams records where the format allows, so memory stays roughly flat.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Leading zeros in dotted IPv4 are octal to some libraries. 4-byte ASNs can be written as plain integers or in asdot notation. CIDR blocks with host bits set are accepted by some tools and rejected by others. Private and reserved ranges change slowly but do change (RFC 6890 and successors). Zone identifiers such as %eth0 are part of link-local IPv6 text. IPv6 addresses have several valid textual forms for the same value.

## Example report

```
suqix: record 1: warn - leading zeros in dotted IPv4 are octal to some libraries
suqix: record 2: fix - 4-byte ASNs can be written as plain integers or in asdot not
suqix: record 3: ok - CIDR blocks with host bits set are accepted by some tools an
suqix: record 4: fix - private and reserved ranges change slowly but do change (RFC
suqix: record 5: fix - zone identifiers such as %eth0 are part of link-local IPv6 t
suqix: record 6: ok - IPv6 addresses have several valid textual forms for the same
suqix: record 7: fix - leading zeros in dotted IPv4 are octal to some libraries
suqix: record 8: ok - 4-byte ASNs can be written as plain integers or in asdot not
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. Errors go to stderr and findings to stdout. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
