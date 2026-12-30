# tireq

tireq is a small Python tool for err count on log files: it reads input, reports what it finds, and exits with a clear status code.

tireq: compact log utility for err count (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: timestamps come in several formats in the same file once services are mixed, and multi-line stack traces break line-oriented tools.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m tireq input.log
```

Or from code:

```python
from main import run

status = run(["--strict", "data.log"])
print(status)
```

Exit status is 0 when every line passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--report json` | print findings as one JSON object per line |
| `--max N` | stop after N lines |
| `--fix` | write a corrected copy next to the input |
| `--strict` | fail on the first problem instead of collecting all of them |

## Edge cases it handles

- Trace IDs may be hex, UUIDs or base64 depending on the tracer.
- Log rotation can split one event across two files.
- ANSI colour codes end up in files when a TTY is detected wrongly.

## FAQ

**Does it change my log files?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Limitations

It does not try to repair every malformed line; it reports what it cannot handle.

## Contributing

Small pull requests with a test case are welcome.

## Background

Timestamps come in several formats in the same file once services are mixed. Multi-line stack traces break line-oriented tools. Trace IDs may be hex, UUIDs or base64 depending on the tracer. Log rotation can split one event across two files. ANSI colour codes end up in files when a TTY is detected wrongly. Time zones are often implied rather than written.

## Example report

```
tireq: line 1: warn - timestamps come in several formats in the same file once ser
tireq: line 2: warn - multi-line stack traces break line-oriented tools
tireq: line 3: warn - trace IDs may be hex, UUIDs or base64 depending on the trace
tireq: line 4: fix - log rotation can split one event across two files
tireq: line 5: ok - ANSI colour codes end up in files when a TTY is detected wro
tireq: line 6: fix - time zones are often implied rather than written
tireq: line 7: fix - timestamps come in several formats in the same file once ser
tireq: line 8: ok - multi-line stack traces break line-oriented tools
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
