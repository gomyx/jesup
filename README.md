# qiweq

qiweq grew out of a script I kept copying between projects to handle lease map in cron schedules.

qiweq: compact cron utility for lease map (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: day-of-month and day-of-week are OR-ed in classic cron, not AND-ed, and time zones must be explicit or the host clock decides.

## Usage

```sh
npx qiweq input.cron
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.cron"]);
console.log(status);
```

Exit status is 0 when every expression passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- @reboot and other macros are not portable across schedulers.
- Quiet hours spanning midnight need wrap-around logic.
- Daylight-saving transitions can skip or repeat a scheduled hour.
- Some implementations accept seconds as a sixth field and others reject it.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N expressions |
| `--fix` | write a corrected copy next to the input |
| `--quiet` | print nothing, only set the exit code |

## Limitations

It does not try to repair every malformed expression; it reports what it cannot handle.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Day-of-month and day-of-week are OR-ed in classic cron, not AND-ed. Time zones must be explicit or the host clock decides. @reboot and other macros are not portable across schedulers. Quiet hours spanning midnight need wrap-around logic. Daylight-saving transitions can skip or repeat a scheduled hour. Some implementations accept seconds as a sixth field and others reject it.

## Example report

```
qiweq: expression 1: warn - day-of-month and day-of-week are OR-ed in classic cron, not 
qiweq: expression 2: warn - time zones must be explicit or the host clock decides
qiweq: expression 3: ok - @reboot and other macros are not portable across schedulers
qiweq: expression 4: fix - quiet hours spanning midnight need wrap-around logic
qiweq: expression 5: fix - daylight-saving transitions can skip or repeat a scheduled h
qiweq: expression 6: fix - some implementations accept seconds as a sixth field and oth
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.

## Scope

qiweq only handles lease map for cron schedules. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.
