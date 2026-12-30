# fowiv

fowiv is a small TypeScript tool for fnv1a stats on checksums and digests: it reads input, reports what it finds, and exits with a clear status code.

fowiv: compact hash utility for fnv1a stats (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
npx fowiv input.hash
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--fix", "data.hash"]);
console.log(status);
```

Exit status is 0 when every digest passes, 1 when something needs attention, 2 on bad input.

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: SRI strings prefix the algorithm name, which plain digests lack, and base64 and base64url encodings differ in two characters and padding.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Edge cases it handles

- The same file hashed in text mode on Windows can differ.
- Line-ending conversion changes the hash of a text file.
- Hex digests may be upper or lower case for the same value.
- Truncated digests are common in UIs but weaker.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--quiet` | print nothing, only set the exit code |

## Limitations

It does not try to repair every malformed digest; it reports what it cannot handle.

## FAQ

**Does it change my checksums and digests?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**What about very large inputs?**
It streams digests where the format allows, so memory stays roughly flat.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

SRI strings prefix the algorithm name, which plain digests lack. Base64 and base64url encodings differ in two characters and padding. The same file hashed in text mode on Windows can differ. Line-ending conversion changes the hash of a text file. Hex digests may be upper or lower case for the same value. Truncated digests are common in UIs but weaker.

## Example report

```
fowiv: digest 1: warn - SRI strings prefix the algorithm name, which plain digests l
fowiv: digest 2: ok - base64 and base64url encodings differ in two characters and 
fowiv: digest 3: warn - the same file hashed in text mode on Windows can differ
fowiv: digest 4: ok - line-ending conversion changes the hash of a text file
fowiv: digest 5: ok - hex digests may be upper or lower case for the same value
fowiv: digest 6: ok - truncated digests are common in UIs but weaker
fowiv: digest 7: ok - SRI strings prefix the algorithm name, which plain digests l
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

The parser never guesses silently; it reports ambiguity. Findings are sorted so output is stable. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
