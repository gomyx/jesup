# hiweb

hiweb checks HTTP exchanges for alt count problems and prints a short, stable report you can diff in CI.

hiweb: compact http utility for alt count (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: redirects drop or keep the method depending on the status code, and Vary: Origin is needed when the allowed origin depends on the request.

## Usage

```sh
python -m hiweb input.http
```

Or from code:

```python
from main import run

status = run(["--fix", "data.http"])
print(status)
```

Exit status is 0 when every request passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- A 304 response carries no body, so validators matter.
- Header names are case-insensitive but some proxies still mangle them.
- A CORS preflight is only sent for non-simple methods or headers.
- Access-Control-Allow-Origin cannot be '*' when credentials are included.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N requests |
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |

## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Redirects drop or keep the method depending on the status code. Vary: Origin is needed when the allowed origin depends on the request. A 304 response carries no body, so validators matter. Header names are case-insensitive but some proxies still mangle them. A CORS preflight is only sent for non-simple methods or headers. Access-Control-Allow-Origin cannot be '*' when credentials are included.

## Example report

```
hiweb: request 1: ok - redirects drop or keep the method depending on the status co
hiweb: request 2: ok - Vary: Origin is needed when the allowed origin depends on th
hiweb: request 3: warn - a 304 response carries no body, so validators matter
hiweb: request 4: warn - header names are case-insensitive but some proxies still man
hiweb: request 5: warn - a CORS preflight is only sent for non-simple methods or head
hiweb: request 6: fix - Access-Control-Allow-Origin cannot be '*' when credentials a
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Errors go to stderr and findings to stdout. Findings are sorted so output is stable.

## Changelog

- 0.1.0: first release.

## Scope

hiweb only handles alt count for HTTP exchanges. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.
