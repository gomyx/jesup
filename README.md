# danep

danep is a small TypeScript tool for sha1 fix on checksums and digests: it reads input, reports what it finds, and exits with a clear status code.

danep: compact hash utility for sha1 fix (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
npx danep input.hash
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--fix", "data.hash"]);
console.log(status);
```

Exit status is 0 when every digest passes, 1 when something needs attention, 2 on bad input.

## Why

Two details cause most bugs here. First, base64 and base64url encodings differ in two characters and padding. Second, hex digests may be upper or lower case for the same value.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Edge cases it handles

- The same file hashed in text mode on Windows can differ.
- Line-ending conversion changes the hash of a text file.
- Truncated digests are common in UIs but weaker.
- SRI strings prefix the algorithm name, which plain digests lack.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--report json` | print findings as one JSON object per line |
| `--quiet` | print nothing, only set the exit code |
| `--max N` | stop after N digests |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams digests where the format allows, so memory stays roughly flat.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Base64 and base64url encodings differ in two characters and padding. Hex digests may be upper or lower case for the same value. The same file hashed in text mode on Windows can differ. Line-ending conversion changes the hash of a text file. Truncated digests are common in UIs but weaker. SRI strings prefix the algorithm name, which plain digests lack.

## Example report

```
danep: digest 1: warn - base64 and base64url encodings differ in two characters and 
danep: digest 2: ok - hex digests may be upper or lower case for the same value
danep: digest 3: ok - the same file hashed in text mode on Windows can differ
danep: digest 4: warn - line-ending conversion changes the hash of a text file
danep: digest 5: fix - truncated digests are common in UIs but weaker
danep: digest 6: warn - SRI strings prefix the algorithm name, which plain digests l
danep: digest 7: ok - base64 and base64url encodings differ in two characters and 
danep: digest 8: fix - hex digests may be upper or lower case for the same value
danep: digest 9: warn - the same file hashed in text mode on Windows can differ
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
