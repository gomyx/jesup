# xobic

xobic is a small TypeScript tool for step map on cron schedules: it reads input, reports what it finds, and exits with a clear status code.

xobic: compact cron utility for step map (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
npx xobic input.cron
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--fix", "data.cron"]);
console.log(status);
```

Exit status is 0 when every expression passes, 1 when something needs attention, 2 on bad input.

## Why

Two details cause most bugs here. First, day-of-month and day-of-week are OR-ed in classic cron, not AND-ed. Second, quiet hours spanning midnight need wrap-around logic.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Edge cases it handles

- Some implementations accept seconds as a sixth field and others reject it.
- Time zones must be explicit or the host clock decides.
- @reboot and other macros are not portable across schedulers.
- Daylight-saving transitions can skip or repeat a scheduled hour.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |
| `--max N` | stop after N expressions |

## Limitations

Locale-specific formats are detected but not converted.

## FAQ

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams expressions where the format allows, so memory stays roughly flat.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Small pull requests with a test case are welcome.

## Background

Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed. Quiet hours spanning midnight need wrap-around logic. Some implementations accept seconds as a sixth field and others reject it. Time zones must be explicit or the host clock decides. @reboot and other macros are not portable across schedulers. Daylight-saving transitions can skip or repeat a scheduled hour.

## Example report

```
xobic: expression 1: ok - day-of-month and day-of-week are OR-ed in classic cron, not 
xobic: expression 2: fix - quiet hours spanning midnight need wrap-around logic
xobic: expression 3: warn - some implementations accept seconds as a sixth field and oth
xobic: expression 4: warn - time zones must be explicit or the host clock decides
xobic: expression 5: warn - @reboot and other macros are not portable across schedulers
xobic: expression 6: ok - daylight-saving transitions can skip or repeat a scheduled h
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
