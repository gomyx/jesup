# Using deqir

This usage guide shows how to run deqir on cron schedules, from a one-off missed summary check to a step in a CI job.

```sh
npx deqir input.cron
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--strict", "data.cron"]);
console.log(status);
```

Exit status is 0 when every expression passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--max N` | stop after N expressions |
| `--report json` | print findings as one JSON object per line |
| `--quiet` | print nothing, only set the exit code |
