# xuvam

xuvam grew out of a script I kept copying between projects to handle diff summary in JSON documents.

xuvam: compact json utility for diff summary (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

The tool exists because a UTF-8 byte order mark before the first brace breaks many strict parsers. A related trap is that duplicate object keys are legal per RFC 8259 but most parsers keep only the last one.

## Usage

```sh
npx xuvam input.json
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.json"]);
console.log(status);
```

Exit status is 0 when every document passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- NaN and Infinity are not valid JSON even though JavaScript can print them.
- Integers above 2^53 lose precision when parsed as IEEE-754 doubles.
- Key order is not significant, so canonical output needs an explicit sort.
- Deeply nested arrays can exhaust a recursive parser's stack.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N documents |
| `--quiet` | print nothing, only set the exit code |
| `--strict` | fail on the first problem instead of collecting all of them |

## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

A UTF-8 byte order mark before the first brace breaks many strict parsers. Duplicate object keys are legal per RFC 8259 but most parsers keep only the last one. NaN and Infinity are not valid JSON even though JavaScript can print them. Integers above 2^53 lose precision when parsed as IEEE-754 doubles. Key order is not significant, so canonical output needs an explicit sort. Deeply nested arrays can exhaust a recursive parser's stack.

## Example report

```
xuvam: document 1: ok - a UTF-8 byte order mark before the first brace breaks many s
xuvam: document 2: ok - duplicate object keys are legal per RFC 8259 but most parser
xuvam: document 3: ok - NaN and Infinity are not valid JSON even though JavaScript c
xuvam: document 4: ok - integers above 2^53 lose precision when parsed as IEEE-754 d
xuvam: document 5: ok - key order is not significant, so canonical output needs an e
xuvam: document 6: warn - deeply nested arrays can exhaust a recursive parser's stack
xuvam: document 7: warn - a UTF-8 byte order mark before the first brace breaks many s
xuvam: document 8: warn - duplicate object keys are legal per RFC 8259 but most parser
xuvam: document 9: ok - NaN and Infinity are not valid JSON even though JavaScript c
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. Findings are sorted so output is stable.

## Changelog

- 0.1.0: first release.
