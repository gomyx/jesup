# zazex

zazex is a small TypeScript tool for dow diff on cron schedules: it reads input, reports what it finds, and exits with a clear status code.

zazex: compact cron utility for dow diff (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Usage

```sh
npx zazex input.cron
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.cron"]);
console.log(status);
```

Exit status is 0 when every expression passes, 1 when something needs attention, 2 on bad input.

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: quiet hours spanning midnight need wrap-around logic, and day-of-month and day-of-week are OR-ed in classic cron, not AND-ed.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Edge cases it handles

- Some implementations accept seconds as a sixth field and others reject it.
- Daylight-saving transitions can skip or repeat a scheduled hour.
- Time zones must be explicit or the host clock decides.
- @reboot and other macros are not portable across schedulers.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--quiet` | print nothing, only set the exit code |
| `--max N` | stop after N expressions |
| `--report json` | print findings as one JSON object per line |

## Limitations

It does not try to repair every malformed expression; it reports what it cannot handle.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams expressions where the format allows, so memory stays roughly flat.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Does it change my cron schedules?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Quiet hours spanning midnight need wrap-around logic. Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed. Some implementations accept seconds as a sixth field and others reject it. Daylight-saving transitions can skip or repeat a scheduled hour. Time zones must be explicit or the host clock decides. @reboot and other macros are not portable across schedulers.

## Example report

```
zazex: expression 1: fix - quiet hours spanning midnight need wrap-around logic
zazex: expression 2: warn - day-of-month and day-of-week are OR-ed in classic cron, not 
zazex: expression 3: warn - some implementations accept seconds as a sixth field and oth
zazex: expression 4: ok - daylight-saving transitions can skip or repeat a scheduled h
zazex: expression 5: ok - time zones must be explicit or the host clock decides
zazex: expression 6: fix - @reboot and other macros are not portable across schedulers
zazex: expression 7: fix - quiet hours spanning midnight need wrap-around logic
zazex: expression 8: warn - day-of-month and day-of-week are OR-ed in classic cron, not 
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
