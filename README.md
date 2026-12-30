# kemic

kemic is a small TypeScript tool for pointer summary on JSON documents: it reads input, reports what it finds, and exits with a clear status code.

kemic: compact json utility for pointer summary (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, deeply nested arrays can exhaust a recursive parser's stack. Second, NaN and Infinity are not valid JSON even though JavaScript can print them.

## Usage

```sh
npx kemic input.json
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.json"]);
console.log(status);
```

Exit status is 0 when every document passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Integers above 2^53 lose precision when parsed as IEEE-754 doubles.
- Key order is not significant, so canonical output needs an explicit sort.
- A UTF-8 byte order mark before the first brace breaks many strict parsers.
- Duplicate object keys are legal per RFC 8259 but most parsers keep only the last one.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N documents |

## Limitations

It does not try to repair every malformed document; it reports what it cannot handle.

## Contributing

Small pull requests with a test case are welcome.

## Background

Deeply nested arrays can exhaust a recursive parser's stack. NaN and Infinity are not valid JSON even though JavaScript can print them. Integers above 2^53 lose precision when parsed as IEEE-754 doubles. Key order is not significant, so canonical output needs an explicit sort. A UTF-8 byte order mark before the first brace breaks many strict parsers. Duplicate object keys are legal per RFC 8259 but most parsers keep only the last one.

## Example report

```
kemic: document 1: warn - deeply nested arrays can exhaust a recursive parser's stack
kemic: document 2: warn - NaN and Infinity are not valid JSON even though JavaScript c
kemic: document 3: fix - integers above 2^53 lose precision when parsed as IEEE-754 d
kemic: document 4: ok - key order is not significant, so canonical output needs an e
kemic: document 5: warn - a UTF-8 byte order mark before the first brace breaks many s
kemic: document 6: fix - duplicate object keys are legal per RFC 8259 but most parser
kemic: document 7: ok - deeply nested arrays can exhaust a recursive parser's stack
kemic: document 8: fix - NaN and Infinity are not valid JSON even though JavaScript c
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. The parser never guesses silently; it reports ambiguity. Findings are sorted so output is stable.

## Changelog

- 0.1.0: first release.
