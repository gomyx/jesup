# qikub

qikub is a small TypeScript tool for etag count on checksums and digests: it reads input, reports what it finds, and exits with a clear status code.

qikub: compact hash utility for etag count (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, the same file hashed in text mode on Windows can differ. Second, line-ending conversion changes the hash of a text file.

## Usage

```sh
npx qikub input.hash
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--strict", "data.hash"]);
console.log(status);
```

Exit status is 0 when every digest passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Hex digests may be upper or lower case for the same value.
- Truncated digests are common in UIs but weaker.
- Base64 and base64url encodings differ in two characters and padding.
- SRI strings prefix the algorithm name, which plain digests lack.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N digests |

## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Small pull requests with a test case are welcome.

## Background

The same file hashed in text mode on Windows can differ. Line-ending conversion changes the hash of a text file. Hex digests may be upper or lower case for the same value. Truncated digests are common in UIs but weaker. Base64 and base64url encodings differ in two characters and padding. SRI strings prefix the algorithm name, which plain digests lack.

## Example report

```
qikub: digest 1: warn - the same file hashed in text mode on Windows can differ
qikub: digest 2: ok - line-ending conversion changes the hash of a text file
qikub: digest 3: fix - hex digests may be upper or lower case for the same value
qikub: digest 4: warn - truncated digests are common in UIs but weaker
qikub: digest 5: ok - base64 and base64url encodings differ in two characters and 
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Findings are sorted so output is stable. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.

## Scope

qikub only handles etag count for checksums and digests. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.

## Status

The project is young but used daily. Each release is listed on the releases page with notes, and the changelog file mirrors those notes.
