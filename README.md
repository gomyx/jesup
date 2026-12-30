# cunix

cunix grew out of a script I kept copying between projects to handle crc32 stats in checksums and digests.

cunix: compact hash utility for crc32 stats (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
npx cunix input.hash
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.hash"]);
console.log(status);
```

Exit status is 0 when every digest passes, 1 when something needs attention, 2 on bad input.

## Why

Two details cause most bugs here. First, truncated digests are common in UIs but weaker. Second, SRI strings prefix the algorithm name, which plain digests lack.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Edge cases it handles

- The same file hashed in text mode on Windows can differ.
- Base64 and base64url encodings differ in two characters and padding.
- Line-ending conversion changes the hash of a text file.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N digests |
| `--stdin` | read from standard input instead of a file |
| `--quiet` | print nothing, only set the exit code |

## Limitations

It does not try to repair every malformed digest; it reports what it cannot handle.

## FAQ

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**What about very large inputs?**
It streams digests where the format allows, so memory stays roughly flat.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Truncated digests are common in UIs but weaker. SRI strings prefix the algorithm name, which plain digests lack. The same file hashed in text mode on Windows can differ. Base64 and base64url encodings differ in two characters and padding. Line-ending conversion changes the hash of a text file. Hex digests may be upper or lower case for the same value.

## Example report

```
cunix: digest 1: fix - truncated digests are common in UIs but weaker
cunix: digest 2: fix - SRI strings prefix the algorithm name, which plain digests l
cunix: digest 3: warn - the same file hashed in text mode on Windows can differ
cunix: digest 4: warn - base64 and base64url encodings differ in two characters and 
cunix: digest 5: ok - line-ending conversion changes the hash of a text file
cunix: digest 6: warn - hex digests may be upper or lower case for the same value
cunix: digest 7: warn - truncated digests are common in UIs but weaker
cunix: digest 8: warn - SRI strings prefix the algorithm name, which plain digests l
cunix: digest 9: fix - the same file hashed in text mode on Windows can differ
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
