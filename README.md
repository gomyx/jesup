# velud

velud grew out of a script I kept copying between projects to handle export watch in environment files.

velud: compact env utility for export watch (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Usage

```sh
npx velud input.env
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.env"]);
console.log(status);
```

Exit status is 0 when every variable passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--max N` | stop after N variables |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--stdin` | read from standard input instead of a file |
| `--quiet` | print nothing, only set the exit code |

## Why

The tool exists because multi-line values need quotes and are often mishandled. A related trap is that secrets end up in .env files that get committed.

## Edge cases it handles

- Export prefixes are accepted by some loaders and not others.
- .env files have no single standard for quoting or escaping.
- Variable expansion like ${VAR} is loader-specific.

## FAQ

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Multi-line values need quotes and are often mishandled. Secrets end up in .env files that get committed. Export prefixes are accepted by some loaders and not others. .env files have no single standard for quoting or escaping. Variable expansion like ${VAR} is loader-specific. Duplicate keys silently override earlier ones.

## Example report

```
velud: variable 1: ok - multi-line values need quotes and are often mishandled
velud: variable 2: ok - secrets end up in .env files that get committed
velud: variable 3: ok - export prefixes are accepted by some loaders and not others
velud: variable 4: warn - .env files have no single standard for quoting or escaping
velud: variable 5: fix - variable expansion like ${VAR} is loader-specific
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.

## Scope

velud only handles export watch for environment files. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.
