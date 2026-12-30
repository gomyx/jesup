# quciz

quciz checks network identifiers for asn watch problems and prints a short, stable report you can diff in CI.

quciz: compact net utility for asn watch (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
python -m quciz input.net
```

Or from code:

```python
from main import run

status = run(["--fix", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Why

The tool exists because private and reserved ranges change slowly but do change (RFC 6890 and successors). A related trap is that 4-byte ASNs can be written as plain integers or in asdot notation.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Edge cases it handles

- IPv6 addresses have several valid textual forms for the same value.
- Leading zeros in dotted IPv4 are octal to some libraries.
- Zone identifiers such as %eth0 are part of link-local IPv6 text.
- CIDR blocks with host bits set are accepted by some tools and rejected by others.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--fix` | write a corrected copy next to the input |
| `--quiet` | print nothing, only set the exit code |

## Limitations

Locale-specific formats are detected but not converted.

## FAQ

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Does it change my network identifiers?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Private and reserved ranges change slowly but do change (RFC 6890 and successors). 4-byte ASNs can be written as plain integers or in asdot notation. IPv6 addresses have several valid textual forms for the same value. Leading zeros in dotted IPv4 are octal to some libraries. Zone identifiers such as %eth0 are part of link-local IPv6 text. CIDR blocks with host bits set are accepted by some tools and rejected by others.

## Example report

```
quciz: record 1: fix - private and reserved ranges change slowly but do change (RFC
quciz: record 2: fix - 4-byte ASNs can be written as plain integers or in asdot not
quciz: record 3: warn - IPv6 addresses have several valid textual forms for the same
quciz: record 4: warn - leading zeros in dotted IPv4 are octal to some libraries
quciz: record 5: fix - zone identifiers such as %eth0 are part of link-local IPv6 t
quciz: record 6: warn - CIDR blocks with host bits set are accepted by some tools an
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Errors go to stderr and findings to stdout. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
