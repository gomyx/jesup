# nogus

This repository holds nogus, a dependency-free TypeScript helper that makes spring watch on cron schedules predictable.

nogus: compact cron utility for spring watch (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

The tool exists because some implementations accept seconds as a sixth field and others reject it. A related trap is that day-of-month and day-of-week are OR-ed in classic cron, not AND-ed.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Usage

```sh
npx nogus input.cron
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--fix", "data.cron"]);
console.log(status);
```

Exit status is 0 when every expression passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--quiet` | print nothing, only set the exit code |
| `--report json` | print findings as one JSON object per line |

## Edge cases it handles

- Daylight-saving transitions can skip or repeat a scheduled hour.
- Quiet hours spanning midnight need wrap-around logic.
- @reboot and other macros are not portable across schedulers.
- Time zones must be explicit or the host clock decides.

## FAQ

**What about very large inputs?**
It streams expressions where the format allows, so memory stays roughly flat.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.


## Limitations

It does not try to repair every malformed expression; it reports what it cannot handle.

## Contributing

Small pull requests with a test case are welcome.

## Background

Some implementations accept seconds as a sixth field and others reject it. Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed. Daylight-saving transitions can skip or repeat a scheduled hour. Quiet hours spanning midnight need wrap-around logic. @reboot and other macros are not portable across schedulers. Time zones must be explicit or the host clock decides.

## Example report

```
nogus: expression 1: ok - some implementations accept seconds as a sixth field and oth
nogus: expression 2: ok - day-of-month and day-of-week are OR-ed in classic cron, not 
nogus: expression 3: warn - daylight-saving transitions can skip or repeat a scheduled h
nogus: expression 4: ok - quiet hours spanning midnight need wrap-around logic
nogus: expression 5: fix - @reboot and other macros are not portable across schedulers
nogus: expression 6: fix - time zones must be explicit or the host clock decides
nogus: expression 7: warn - some implementations accept seconds as a sixth field and oth
nogus: expression 8: warn - day-of-month and day-of-week are OR-ed in classic cron, not 
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
