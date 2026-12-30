# cikaq

cikaq is a small Python tool for cidr watch on network identifiers: it reads input, reports what it finds, and exits with a clear status code.

cikaq: compact net utility for cidr watch (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

The tool exists because 4-byte ASNs can be written as plain integers or in asdot notation. A related trap is that zone identifiers such as %eth0 are part of link-local IPv6 text.

## Usage

```sh
python -m cikaq input.net
```

Or from code:

```python
from main import run

status = run(["--strict", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Private and reserved ranges change slowly but do change (RFC 6890 and successors).
- IPv6 addresses have several valid textual forms for the same value.
- CIDR blocks with host bits set are accepted by some tools and rejected by others.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |
| `--max N` | stop after N records |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

4-byte ASNs can be written as plain integers or in asdot notation. Zone identifiers such as %eth0 are part of link-local IPv6 text. Private and reserved ranges change slowly but do change (RFC 6890 and successors). IPv6 addresses have several valid textual forms for the same value. CIDR blocks with host bits set are accepted by some tools and rejected by others. Leading zeros in dotted IPv4 are octal to some libraries.

## Example report

```
cikaq: record 1: ok - 4-byte ASNs can be written as plain integers or in asdot not
cikaq: record 2: fix - zone identifiers such as %eth0 are part of link-local IPv6 t
cikaq: record 3: warn - private and reserved ranges change slowly but do change (RFC
cikaq: record 4: warn - IPv6 addresses have several valid textual forms for the same
cikaq: record 5: ok - CIDR blocks with host bits set are accepted by some tools an
cikaq: record 6: fix - leading zeros in dotted IPv4 are octal to some libraries
cikaq: record 7: warn - 4-byte ASNs can be written as plain integers or in asdot not
cikaq: record 8: ok - zone identifiers such as %eth0 are part of link-local IPv6 t
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

The parser never guesses silently; it reports ambiguity. There is no configuration file, only flags. Defaults are strict; flags relax them.

## Changelog

- 0.1.0: first release.
