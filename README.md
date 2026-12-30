# zorif

zorif grew out of a script I kept copying between projects to handle etag audit in checksums and digests.

zorif: compact hash utility for etag audit (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
npx zorif input.hash
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.hash"]);
console.log(status);
```

Exit status is 0 when every digest passes, 1 when something needs attention, 2 on bad input.

## Why

Two details cause most bugs here. First, line-ending conversion changes the hash of a text file. Second, SRI strings prefix the algorithm name, which plain digests lack.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Edge cases it handles

- The same file hashed in text mode on Windows can differ.
- Base64 and base64url encodings differ in two characters and padding.
- Truncated digests are common in UIs but weaker.
- Hex digests may be upper or lower case for the same value.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--fix` | write a corrected copy next to the input |
| `--max N` | stop after N digests |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## FAQ

**What about very large inputs?**
It streams digests where the format allows, so memory stays roughly flat.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Small pull requests with a test case are welcome.

## Background

Line-ending conversion changes the hash of a text file. SRI strings prefix the algorithm name, which plain digests lack. The same file hashed in text mode on Windows can differ. Base64 and base64url encodings differ in two characters and padding. Truncated digests are common in UIs but weaker. Hex digests may be upper or lower case for the same value.

## Example report

```
zorif: digest 1: fix - line-ending conversion changes the hash of a text file
zorif: digest 2: fix - SRI strings prefix the algorithm name, which plain digests l
zorif: digest 3: warn - the same file hashed in text mode on Windows can differ
zorif: digest 4: fix - base64 and base64url encodings differ in two characters and 
zorif: digest 5: fix - truncated digests are common in UIs but weaker
zorif: digest 6: fix - hex digests may be upper or lower case for the same value
zorif: digest 7: warn - line-ending conversion changes the hash of a text file
zorif: digest 8: fix - SRI strings prefix the algorithm name, which plain digests l
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. Defaults are strict; flags relax them. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
