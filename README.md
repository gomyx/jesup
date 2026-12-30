# tapoh

tapoh checks log files for trace summary problems and prints a short, stable report you can diff in CI.

tapoh: compact log utility for trace summary (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, log rotation can split one event across two files. Second, timestamps come in several formats in the same file once services are mixed.

## Usage

```sh
python -m tapoh input.log
```

Or from code:

```python
from main import run

status = run(["--fix", "data.log"])
print(status)
```

Exit status is 0 when every line passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Time zones are often implied rather than written.
- Multi-line stack traces break line-oriented tools.
- ANSI colour codes end up in files when a TTY is detected wrongly.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N lines |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Small pull requests with a test case are welcome.

## Background

Log rotation can split one event across two files. Timestamps come in several formats in the same file once services are mixed. Time zones are often implied rather than written. Multi-line stack traces break line-oriented tools. ANSI colour codes end up in files when a TTY is detected wrongly. Trace IDs may be hex, UUIDs or base64 depending on the tracer.

## Example report

```
tapoh: line 1: fix - log rotation can split one event across two files
tapoh: line 2: fix - timestamps come in several formats in the same file once ser
tapoh: line 3: fix - time zones are often implied rather than written
tapoh: line 4: warn - multi-line stack traces break line-oriented tools
tapoh: line 5: fix - ANSI colour codes end up in files when a TTY is detected wro
tapoh: line 6: ok - trace IDs may be hex, UUIDs or base64 depending on the trace
tapoh: line 7: ok - log rotation can split one event across two files
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.

## Scope

tapoh only handles trace summary for log files. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.

## Status

The project is young but used daily. Each release is listed on the releases page with notes, and the changelog file mirrors those notes.
