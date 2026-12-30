# nosum

This repository holds nosum, a dependency-free TypeScript helper that makes jitter watch on cron schedules predictable.

nosum: compact cron utility for jitter watch (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, quiet hours spanning midnight need wrap-around logic. Second, some implementations accept seconds as a sixth field and others reject it.

## Usage

```sh
npx nosum input.cron
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.cron"]);
console.log(status);
```

Exit status is 0 when every expression passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Daylight-saving transitions can skip or repeat a scheduled hour.
- Time zones must be explicit or the host clock decides.
- Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N expressions |

## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Quiet hours spanning midnight need wrap-around logic. Some implementations accept seconds as a sixth field and others reject it. Daylight-saving transitions can skip or repeat a scheduled hour. Time zones must be explicit or the host clock decides. Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed. @reboot and other macros are not portable across schedulers.

## Example report

```
nosum: expression 1: fix - quiet hours spanning midnight need wrap-around logic
nosum: expression 2: ok - some implementations accept seconds as a sixth field and oth
nosum: expression 3: ok - daylight-saving transitions can skip or repeat a scheduled h
nosum: expression 4: warn - time zones must be explicit or the host clock decides
nosum: expression 5: ok - day-of-month and day-of-week are OR-ed in classic cron, not 
nosum: expression 6: warn - @reboot and other macros are not portable across schedulers
nosum: expression 7: ok - quiet hours spanning midnight need wrap-around logic
nosum: expression 8: fix - some implementations accept seconds as a sixth field and oth
nosum: expression 9: warn - daylight-saving transitions can skip or repeat a scheduled h
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. Defaults are strict; flags relax them. Findings are sorted so output is stable.

## Changelog

- 0.1.0: first release.
