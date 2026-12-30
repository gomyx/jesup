# daguf

daguf is a small TypeScript tool for sort trace on JSON documents: it reads input, reports what it finds, and exits with a clear status code.

daguf: compact json utility for sort trace (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: key order is not significant, so canonical output needs an explicit sort, and a UTF-8 byte order mark before the first brace breaks many strict parsers.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Usage

```sh
npx daguf input.json
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--fix", "data.json"]);
console.log(status);
```

Exit status is 0 when every document passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N documents |
| `--quiet` | print nothing, only set the exit code |
| `--fix` | write a corrected copy next to the input |

## Edge cases it handles

- Integers above 2^53 lose precision when parsed as IEEE-754 doubles.
- NaN and Infinity are not valid JSON even though JavaScript can print them.
- Deeply nested arrays can exhaust a recursive parser's stack.
- Duplicate object keys are legal per RFC 8259 but most parsers keep only the last one.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams documents where the format allows, so memory stays roughly flat.


## Limitations

It does not try to repair every malformed document; it reports what it cannot handle.

## Contributing

Small pull requests with a test case are welcome.

## Background

Key order is not significant, so canonical output needs an explicit sort. A UTF-8 byte order mark before the first brace breaks many strict parsers. Integers above 2^53 lose precision when parsed as IEEE-754 doubles. NaN and Infinity are not valid JSON even though JavaScript can print them. Deeply nested arrays can exhaust a recursive parser's stack. Duplicate object keys are legal per RFC 8259 but most parsers keep only the last one.

## Example report

```
daguf: document 1: warn - key order is not significant, so canonical output needs an e
daguf: document 2: ok - a UTF-8 byte order mark before the first brace breaks many s
daguf: document 3: ok - integers above 2^53 lose precision when parsed as IEEE-754 d
daguf: document 4: warn - NaN and Infinity are not valid JSON even though JavaScript c
daguf: document 5: warn - deeply nested arrays can exhaust a recursive parser's stack
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Findings are sorted so output is stable. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
