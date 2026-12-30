# mefej

This repository holds mefej, a dependency-free Python helper that makes alt diff on HTTP exchanges predictable.

mefej: compact http utility for alt diff (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, header names are case-insensitive but some proxies still mangle them. Second, a CORS preflight is only sent for non-simple methods or headers.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m mefej input.http
```

Or from code:

```python
from main import run

status = run(["--report", "data.http"])
print(status)
```

Exit status is 0 when every request passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N requests |
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |

## Edge cases it handles

- Vary: Origin is needed when the allowed origin depends on the request.
- Access-Control-Allow-Origin cannot be '*' when credentials are included.
- A 304 response carries no body, so validators matter.

## FAQ

**What about very large inputs?**
It streams requests where the format allows, so memory stays roughly flat.

**Does it change my HTTP exchanges?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.


## Limitations

It does not try to repair every malformed request; it reports what it cannot handle.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Header names are case-insensitive but some proxies still mangle them. A CORS preflight is only sent for non-simple methods or headers. Vary: Origin is needed when the allowed origin depends on the request. Access-Control-Allow-Origin cannot be '*' when credentials are included. A 304 response carries no body, so validators matter. Redirects drop or keep the method depending on the status code.

## Example report

```
mefej: request 1: fix - header names are case-insensitive but some proxies still man
mefej: request 2: fix - a CORS preflight is only sent for non-simple methods or head
mefej: request 3: fix - Vary: Origin is needed when the allowed origin depends on th
mefej: request 4: ok - Access-Control-Allow-Origin cannot be '*' when credentials a
mefej: request 5: warn - a 304 response carries no body, so validators matter
mefej: request 6: warn - redirects drop or keep the method depending on the status co
mefej: request 7: ok - header names are case-insensitive but some proxies still man
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
