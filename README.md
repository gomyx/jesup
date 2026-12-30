# guzek

guzek grew out of a script I kept copying between projects to handle retry summary in HTTP exchanges.

guzek: compact http utility for retry summary (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
python -m guzek input.http
```

Or from code:

```python
from main import run

status = run(["--fix", "data.http"])
print(status)
```

Exit status is 0 when every request passes, 1 when something needs attention, 2 on bad input.

## Why

The tool exists because Vary: Origin is needed when the allowed origin depends on the request. A related trap is that Access-Control-Allow-Origin cannot be '*' when credentials are included.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Edge cases it handles

- A CORS preflight is only sent for non-simple methods or headers.
- Header names are case-insensitive but some proxies still mangle them.
- A 304 response carries no body, so validators matter.
- Redirects drop or keep the method depending on the status code.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N requests |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## FAQ

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams requests where the format allows, so memory stays roughly flat.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Vary: Origin is needed when the allowed origin depends on the request. Access-Control-Allow-Origin cannot be '*' when credentials are included. A CORS preflight is only sent for non-simple methods or headers. Header names are case-insensitive but some proxies still mangle them. A 304 response carries no body, so validators matter. Redirects drop or keep the method depending on the status code.

## Example report

```
guzek: request 1: warn - Vary: Origin is needed when the allowed origin depends on th
guzek: request 2: fix - Access-Control-Allow-Origin cannot be '*' when credentials a
guzek: request 3: fix - a CORS preflight is only sent for non-simple methods or head
guzek: request 4: warn - header names are case-insensitive but some proxies still man
guzek: request 5: warn - a 304 response carries no body, so validators matter
guzek: request 6: fix - redirects drop or keep the method depending on the status co
guzek: request 7: warn - Vary: Origin is needed when the allowed origin depends on th
guzek: request 8: ok - Access-Control-Allow-Origin cannot be '*' when credentials a
guzek: request 9: ok - a CORS preflight is only sent for non-simple methods or head
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Findings are sorted so output is stable. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
