# zumin

zumin is a small Python tool for host score on network identifiers: it reads input, reports what it finds, and exits with a clear status code.

zumin: compact net utility for host score (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: CIDR blocks with host bits set are accepted by some tools and rejected by others, and zone identifiers such as %eth0 are part of link-local IPv6 text.

## Usage

```sh
python -m zumin input.net
```

Or from code:

```python
from main import run

status = run(["--report", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- IPv6 addresses have several valid textual forms for the same value.
- Private and reserved ranges change slowly but do change (RFC 6890 and successors).
- 4-byte ASNs can be written as plain integers or in asdot notation.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--report json` | print findings as one JSON object per line |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

CIDR blocks with host bits set are accepted by some tools and rejected by others. Zone identifiers such as %eth0 are part of link-local IPv6 text. IPv6 addresses have several valid textual forms for the same value. Private and reserved ranges change slowly but do change (RFC 6890 and successors). 4-byte ASNs can be written as plain integers or in asdot notation. Leading zeros in dotted IPv4 are octal to some libraries.

## Example report

```
zumin: record 1: fix - CIDR blocks with host bits set are accepted by some tools an
zumin: record 2: ok - zone identifiers such as %eth0 are part of link-local IPv6 t
zumin: record 3: fix - IPv6 addresses have several valid textual forms for the same
zumin: record 4: fix - private and reserved ranges change slowly but do change (RFC
zumin: record 5: fix - 4-byte ASNs can be written as plain integers or in asdot not
zumin: record 6: ok - leading zeros in dotted IPv4 are octal to some libraries
zumin: record 7: ok - CIDR blocks with host bits set are accepted by some tools an
zumin: record 8: ok - zone identifiers such as %eth0 are part of link-local IPv6 t
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Errors go to stderr and findings to stdout. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
