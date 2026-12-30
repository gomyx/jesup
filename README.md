# durab

durab is a small Python tool for level diff on log files: it reads input, reports what it finds, and exits with a clear status code.

durab: compact log utility for level diff (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
python -m durab input.log
```

Or from code:

```python
from main import run

status = run(["--strict", "data.log"])
print(status)
```

Exit status is 0 when every line passes, 1 when something needs attention, 2 on bad input.

## Why

The tool exists because time zones are often implied rather than written. A related trap is that timestamps come in several formats in the same file once services are mixed.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Edge cases it handles

- ANSI colour codes end up in files when a TTY is detected wrongly.
- Multi-line stack traces break line-oriented tools.
- Log rotation can split one event across two files.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |

## Limitations

Locale-specific formats are detected but not converted.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams lines where the format allows, so memory stays roughly flat.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Does it change my log files?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Time zones are often implied rather than written. Timestamps come in several formats in the same file once services are mixed. ANSI colour codes end up in files when a TTY is detected wrongly. Multi-line stack traces break line-oriented tools. Log rotation can split one event across two files. Trace IDs may be hex, UUIDs or base64 depending on the tracer.

## Example report

```
durab: line 1: ok - time zones are often implied rather than written
durab: line 2: warn - timestamps come in several formats in the same file once ser
durab: line 3: warn - ANSI colour codes end up in files when a TTY is detected wro
durab: line 4: ok - multi-line stack traces break line-oriented tools
durab: line 5: fix - log rotation can split one event across two files
durab: line 6: warn - trace IDs may be hex, UUIDs or base64 depending on the trace
durab: line 7: ok - time zones are often implied rather than written
durab: line 8: warn - timestamps come in several formats in the same file once ser
durab: line 9: ok - ANSI colour codes end up in files when a TTY is detected wro
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Findings are sorted so output is stable. Defaults are strict; flags relax them.

## Changelog

- 0.1.0: first release.
