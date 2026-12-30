# Using zazex

This usage guide shows how to run zazex on cron schedules, from a one-off dow diff check to a step in a CI job.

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

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--quiet` | print nothing, only set the exit code |
| `--max N` | stop after N expressions |
| `--report json` | print findings as one JSON object per line |
