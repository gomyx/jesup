# weqen

This repository holds weqen, a dependency-free Python helper that makes ttl watch on network identifiers predictable.

weqen: compact net utility for ttl watch (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: CIDR blocks with host bits set are accepted by some tools and rejected by others, and leading zeros in dotted IPv4 are octal to some libraries.

## Usage

```sh
python -m weqen input.net
```

Or from code:

```python
from main import run

status = run(["--strict", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Zone identifiers such as %eth0 are part of link-local IPv6 text.
- IPv6 addresses have several valid textual forms for the same value.
- Private and reserved ranges change slowly but do change (RFC 6890 and successors).

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Small pull requests with a test case are welcome.

## Background

CIDR blocks with host bits set are accepted by some tools and rejected by others. Leading zeros in dotted IPv4 are octal to some libraries. Zone identifiers such as %eth0 are part of link-local IPv6 text. IPv6 addresses have several valid textual forms for the same value. Private and reserved ranges change slowly but do change (RFC 6890 and successors). 4-byte ASNs can be written as plain integers or in asdot notation.

## Example report

```
weqen: record 1: warn - CIDR blocks with host bits set are accepted by some tools an
weqen: record 2: ok - leading zeros in dotted IPv4 are octal to some libraries
weqen: record 3: warn - zone identifiers such as %eth0 are part of link-local IPv6 t
weqen: record 4: fix - IPv6 addresses have several valid textual forms for the same
weqen: record 5: warn - private and reserved ranges change slowly but do change (RFC
weqen: record 6: warn - 4-byte ASNs can be written as plain integers or in asdot not
weqen: record 7: ok - CIDR blocks with host bits set are accepted by some tools an
weqen: record 8: fix - leading zeros in dotted IPv4 are octal to some libraries
weqen: record 9: fix - zone identifiers such as %eth0 are part of link-local IPv6 t
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. There is no configuration file, only flags. Defaults are strict; flags relax them.

## Changelog

- 0.1.0: first release.
