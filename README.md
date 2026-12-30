# momuk

momuk now covers reritik, robebuz and putovut, and it is still the one small tool for this job that is easy to read and test.

momuk: compact hash utility for nonce watch (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, SRI strings prefix the algorithm name, which plain digests lack. Second, hex digests may be upper or lower case for the same value.

## Usage

```sh
npx momuk input.hash
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--fix", "data.hash"]);
console.log(status);
```

Exit status is 0 when every digest passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Truncated digests are common in UIs but weaker.
- The same file hashed in text mode on Windows can differ.
- Base64 and base64url encodings differ in two characters and padding.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--max N` | stop after N digests |
| `--strict` | fail on the first problem instead of collecting all of them |

## Limitations

It does not try to repair every malformed digest; it reports what it cannot handle.

## Contributing

Small pull requests with a test case are welcome.

## Background

SRI strings prefix the algorithm name, which plain digests lack. Hex digests may be upper or lower case for the same value. Truncated digests are common in UIs but weaker. The same file hashed in text mode on Windows can differ. Base64 and base64url encodings differ in two characters and padding. Line-ending conversion changes the hash of a text file.

## Example report

```
momuk: digest 1: ok - SRI strings prefix the algorithm name, which plain digests l
momuk: digest 2: fix - hex digests may be upper or lower case for the same value
momuk: digest 3: fix - truncated digests are common in UIs but weaker
momuk: digest 4: fix - the same file hashed in text mode on Windows can differ
momuk: digest 5: fix - base64 and base64url encodings differ in two characters and 
momuk: digest 6: fix - line-ending conversion changes the hash of a text file
momuk: digest 7: warn - SRI strings prefix the algorithm name, which plain digests l
momuk: digest 8: warn - hex digests may be upper or lower case for the same value
momuk: digest 9: warn - truncated digests are common in UIs but weaker
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Errors go to stderr and findings to stdout. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.

## Scope

momuk only handles nonce watch for checksums and digests. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.
