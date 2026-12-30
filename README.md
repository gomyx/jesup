# nasek

nasek is a small TypeScript tool for path sort on environment files: it reads input, reports what it finds, and exits with a clear status code.

nasek: compact env utility for path sort (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
npx nasek input.env
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.env"]);
console.log(status);
```

Exit status is 0 when every variable passes, 1 when something needs attention, 2 on bad input.

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: multi-line values need quotes and are often mishandled, and secrets end up in .env files that get committed.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Edge cases it handles

- Duplicate keys silently override earlier ones.
- Export prefixes are accepted by some loaders and not others.
- .env files have no single standard for quoting or escaping.
- Variable expansion like ${VAR} is loader-specific.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--quiet` | print nothing, only set the exit code |

## Limitations

Locale-specific formats are detected but not converted.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Multi-line values need quotes and are often mishandled. Secrets end up in .env files that get committed. Duplicate keys silently override earlier ones. Export prefixes are accepted by some loaders and not others. .env files have no single standard for quoting or escaping. Variable expansion like ${VAR} is loader-specific.

## Example report

```
nasek: variable 1: ok - multi-line values need quotes and are often mishandled
nasek: variable 2: ok - secrets end up in .env files that get committed
nasek: variable 3: fix - duplicate keys silently override earlier ones
nasek: variable 4: ok - export prefixes are accepted by some loaders and not others
nasek: variable 5: fix - .env files have no single standard for quoting or escaping
nasek: variable 6: fix - variable expansion like ${VAR} is loader-specific
nasek: variable 7: ok - multi-line values need quotes and are often mishandled
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. There is no configuration file, only flags. Defaults are strict; flags relax them.

## Changelog

- 0.1.0: first release.
