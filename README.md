# tobez

tobez is a small Python tool for dedup audit on log files: it reads input, reports what it finds, and exits with a clear status code.

tobez: compact log utility for dedup audit (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

The tool exists because ANSI colour codes end up in files when a TTY is detected wrongly. A related trap is that time zones are often implied rather than written.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m tobez input.log
```

Or from code:

```python
from main import run

status = run(["--fix", "data.log"])
print(status)
```

Exit status is 0 when every line passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N lines |
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |

## Edge cases it handles

- Trace IDs may be hex, UUIDs or base64 depending on the tracer.
- Multi-line stack traces break line-oriented tools.
- Log rotation can split one event across two files.

## FAQ

**Does it change my log files?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**What about very large inputs?**
It streams lines where the format allows, so memory stays roughly flat.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Small pull requests with a test case are welcome.

## Background

ANSI colour codes end up in files when a TTY is detected wrongly. Time zones are often implied rather than written. Trace IDs may be hex, UUIDs or base64 depending on the tracer. Multi-line stack traces break line-oriented tools. Log rotation can split one event across two files. Timestamps come in several formats in the same file once services are mixed.

## Example report

```
tobez: line 1: fix - ANSI colour codes end up in files when a TTY is detected wro
tobez: line 2: warn - time zones are often implied rather than written
tobez: line 3: fix - trace IDs may be hex, UUIDs or base64 depending on the trace
tobez: line 4: ok - multi-line stack traces break line-oriented tools
tobez: line 5: fix - log rotation can split one event across two files
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Errors go to stderr and findings to stdout. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
