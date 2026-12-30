# fatep

fatep is a small TypeScript tool for step sort on cron schedules: it reads input, reports what it finds, and exits with a clear status code.

fatep: compact cron utility for step sort (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, @reboot and other macros are not portable across schedulers. Second, daylight-saving transitions can skip or repeat a scheduled hour.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Usage

```sh
npx fatep input.cron
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.cron"]);
console.log(status);
```

Exit status is 0 when every expression passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |

## Edge cases it handles

- Some implementations accept seconds as a sixth field and others reject it.
- Quiet hours spanning midnight need wrap-around logic.
- Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed.

## FAQ

**Does it change my cron schedules?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**What about very large inputs?**
It streams expressions where the format allows, so memory stays roughly flat.


## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Small pull requests with a test case are welcome.

## Background

@reboot and other macros are not portable across schedulers. Daylight-saving transitions can skip or repeat a scheduled hour. Some implementations accept seconds as a sixth field and others reject it. Quiet hours spanning midnight need wrap-around logic. Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed. Time zones must be explicit or the host clock decides.

## Example report

```
fatep: expression 1: fix - @reboot and other macros are not portable across schedulers
fatep: expression 2: fix - daylight-saving transitions can skip or repeat a scheduled h
fatep: expression 3: fix - some implementations accept seconds as a sixth field and oth
fatep: expression 4: fix - quiet hours spanning midnight need wrap-around logic
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Findings are sorted so output is stable. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.

## Scope

fatep only handles step sort for cron schedules. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.
