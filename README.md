# qavaf

qavaf grew out of a script I kept copying between projects to handle fnv1a lint in checksums and digests.

qavaf: compact hash utility for fnv1a lint (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Usage

```sh
npx qavaf input.hash
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--strict", "data.hash"]);
console.log(status);
```

Exit status is 0 when every digest passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--max N` | stop after N digests |
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |

## Why

The tool exists because SRI strings prefix the algorithm name, which plain digests lack. A related trap is that truncated digests are common in UIs but weaker.

## Edge cases it handles

- Base64 and base64url encodings differ in two characters and padding.
- The same file hashed in text mode on Windows can differ.
- Hex digests may be upper or lower case for the same value.
- Line-ending conversion changes the hash of a text file.

## FAQ

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**What about very large inputs?**
It streams digests where the format allows, so memory stays roughly flat.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

SRI strings prefix the algorithm name, which plain digests lack. Truncated digests are common in UIs but weaker. Base64 and base64url encodings differ in two characters and padding. The same file hashed in text mode on Windows can differ. Hex digests may be upper or lower case for the same value. Line-ending conversion changes the hash of a text file.

## Example report

```
qavaf: digest 1: ok - SRI strings prefix the algorithm name, which plain digests l
qavaf: digest 2: fix - truncated digests are common in UIs but weaker
qavaf: digest 3: warn - base64 and base64url encodings differ in two characters and 
qavaf: digest 4: warn - the same file hashed in text mode on Windows can differ
qavaf: digest 5: ok - hex digests may be upper or lower case for the same value
qavaf: digest 6: warn - line-ending conversion changes the hash of a text file
qavaf: digest 7: warn - SRI strings prefix the algorithm name, which plain digests l
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Errors go to stderr and findings to stdout. Findings are sorted so output is stable.

## Changelog

- 0.1.0: first release.
