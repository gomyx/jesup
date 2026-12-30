# kezuk

This repository holds kezuk, a dependency-free TypeScript helper that makes table lint on Markdown files predictable.

kezuk: compact md utility for table lint (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

The tool exists because CommonMark and GitHub Flavored Markdown disagree on some list and table edge cases. A related trap is that heading anchors differ between renderers when titles contain punctuation or emoji.

## Usage

```sh
npx kezuk input.md
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--fix", "data.md"]);
console.log(status);
```

Exit status is 0 when every file passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Trailing double spaces create hard line breaks that editors often strip.
- HTML blocks inside Markdown switch the parser into a different mode.
- Setext headings (underlined with === or ---) are easy to miss with a regex.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N files |
| `--strict` | fail on the first problem instead of collecting all of them |

## Limitations

It does not try to repair every malformed file; it reports what it cannot handle.

## Contributing

Small pull requests with a test case are welcome.

## Background

CommonMark and GitHub Flavored Markdown disagree on some list and table edge cases. Heading anchors differ between renderers when titles contain punctuation or emoji. Trailing double spaces create hard line breaks that editors often strip. HTML blocks inside Markdown switch the parser into a different mode. Setext headings (underlined with === or ---) are easy to miss with a regex. Fenced code blocks can use backticks or tildes, and the fence length matters.

## Example report

```
kezuk: file 1: warn - CommonMark and GitHub Flavored Markdown disagree on some lis
kezuk: file 2: fix - heading anchors differ between renderers when titles contain
kezuk: file 3: warn - trailing double spaces create hard line breaks that editors 
kezuk: file 4: fix - HTML blocks inside Markdown switch the parser into a differe
kezuk: file 5: fix - setext headings (underlined with === or ---) are easy to mis
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.

## Scope

kezuk only handles table lint for Markdown files. Anything outside that, such as converting formats or fixing unrelated problems, is left to other tools so the output stays small and predictable.
