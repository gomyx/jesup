# hecar

hecar now covers kebelus, pozipuk and busenub, and it is still the one small tool for this job that is easy to read and test.

hecar: compact log utility for json fix (python)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, ANSI colour codes end up in files when a TTY is detected wrongly. Second, trace IDs may be hex, UUIDs or base64 depending on the tracer.

## Usage

```sh
python -m hecar input.log
```

Or from code:

```python
from main import run

status = run(["--report", "data.log"])
print(status)
```

Exit status is 0 when every line passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Multi-line stack traces break line-oriented tools.
- Log rotation can split one event across two files.
- Timestamps come in several formats in the same file once services are mixed.

## Install

```sh
pip install git+https://github.com/gomyx/jesup
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--stdin` | read from standard input instead of a file |

## Limitations

It does not try to repair every malformed line; it reports what it cannot handle.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

ANSI colour codes end up in files when a TTY is detected wrongly. Trace IDs may be hex, UUIDs or base64 depending on the tracer. Multi-line stack traces break line-oriented tools. Log rotation can split one event across two files. Timestamps come in several formats in the same file once services are mixed. Time zones are often implied rather than written.

## Example report

```
hecar: line 1: warn - ANSI colour codes end up in files when a TTY is detected wro
hecar: line 2: warn - trace IDs may be hex, UUIDs or base64 depending on the trace
hecar: line 3: fix - multi-line stack traces break line-oriented tools
hecar: line 4: ok - log rotation can split one event across two files
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

The parser never guesses silently; it reports ambiguity. There is no configuration file, only flags. Defaults are strict; flags relax them.

## Changelog

- 0.1.0: first release.

## Scope

hecar only handles json fix for log files. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.

## Status

The project is young but used daily. Each release is listed on the releases page with notes, and the changelog file mirrors those notes.
