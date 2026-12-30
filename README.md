# buhic

buhic is a small TypeScript tool for window watch on cron schedules: it reads input, reports what it finds, and exits with a clear status code.

buhic: compact cron utility for window watch (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: daylight-saving transitions can skip or repeat a scheduled hour, and day-of-month and day-of-week are OR-ed in classic cron, not AND-ed.

## Usage

```sh
npx buhic input.cron
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.cron"]);
console.log(status);
```

Exit status is 0 when every expression passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Quiet hours spanning midnight need wrap-around logic.
- @reboot and other macros are not portable across schedulers.
- Some implementations accept seconds as a sixth field and others reject it.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--quiet` | print nothing, only set the exit code |
| `--max N` | stop after N expressions |
| `--report json` | print findings as one JSON object per line |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Small pull requests with a test case are welcome.

## Background

Daylight-saving transitions can skip or repeat a scheduled hour. Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed. Quiet hours spanning midnight need wrap-around logic. @reboot and other macros are not portable across schedulers. Some implementations accept seconds as a sixth field and others reject it. Time zones must be explicit or the host clock decides.

## Example report

```
buhic: expression 1: warn - daylight-saving transitions can skip or repeat a scheduled h
buhic: expression 2: ok - day-of-month and day-of-week are OR-ed in classic cron, not 
buhic: expression 3: warn - quiet hours spanning midnight need wrap-around logic
buhic: expression 4: fix - @reboot and other macros are not portable across schedulers
buhic: expression 5: ok - some implementations accept seconds as a sixth field and oth
buhic: expression 6: ok - time zones must be explicit or the host clock decides
buhic: expression 7: warn - daylight-saving transitions can skip or repeat a scheduled h
buhic: expression 8: ok - day-of-month and day-of-week are OR-ed in classic cron, not 
buhic: expression 9: fix - quiet hours spanning midnight need wrap-around logic
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. There is no configuration file, only flags. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
