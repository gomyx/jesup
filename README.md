# sucuw

This repository holds sucuw, a dependency-free Python helper that makes bogon diff on network identifiers predictable.

sucuw: compact net utility for bogon diff (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

The tool exists because CIDR blocks with host bits set are accepted by some tools and rejected by others. A related trap is that zone identifiers such as %eth0 are part of link-local IPv6 text.

## Usage

```sh
python -m sucuw input.net
```

Or from code:

```python
from main import run

status = run(["--strict", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- 4-byte ASNs can be written as plain integers or in asdot notation.
- Leading zeros in dotted IPv4 are octal to some libraries.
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
| `--strict` | fail on the first problem instead of collecting all of them |
| `--quiet` | print nothing, only set the exit code |
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N records |
| `--report json` | print findings as one JSON object per line |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Small pull requests with a test case are welcome.

## Background

CIDR blocks with host bits set are accepted by some tools and rejected by others. Zone identifiers such as %eth0 are part of link-local IPv6 text. 4-byte ASNs can be written as plain integers or in asdot notation. Leading zeros in dotted IPv4 are octal to some libraries. IPv6 addresses have several valid textual forms for the same value. Private and reserved ranges change slowly but do change (RFC 6890 and successors).

## Example report

```
sucuw: record 1: fix - CIDR blocks with host bits set are accepted by some tools an
sucuw: record 2: warn - zone identifiers such as %eth0 are part of link-local IPv6 t
sucuw: record 3: ok - 4-byte ASNs can be written as plain integers or in asdot not
sucuw: record 4: ok - leading zeros in dotted IPv4 are octal to some libraries
sucuw: record 5: warn - IPv6 addresses have several valid textual forms for the same
sucuw: record 6: fix - private and reserved ranges change slowly but do change (RFC
sucuw: record 7: warn - CIDR blocks with host bits set are accepted by some tools an
sucuw: record 8: warn - zone identifiers such as %eth0 are part of link-local IPv6 t
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
