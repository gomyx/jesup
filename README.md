# rofof

This repository holds rofof, a dependency-free TypeScript helper that makes link summary on Markdown files predictable.

rofof: compact md utility for link summary (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: HTML blocks inside Markdown switch the parser into a different mode, and CommonMark and GitHub Flavored Markdown disagree on some list and table edge cases.

## Usage

```sh
npx rofof input.md
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--report", "data.md"]);
console.log(status);
```

Exit status is 0 when every file passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Heading anchors differ between renderers when titles contain punctuation or emoji.
- Trailing double spaces create hard line breaks that editors often strip.
- Setext headings (underlined with === or ---) are easy to miss with a regex.
- Fenced code blocks can use backticks or tildes, and the fence length matters.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Options

| Flag | What it does |
|---|---|
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |
| `--max N` | stop after N files |

## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Small pull requests with a test case are welcome.

## Background

HTML blocks inside Markdown switch the parser into a different mode. CommonMark and GitHub Flavored Markdown disagree on some list and table edge cases. Heading anchors differ between renderers when titles contain punctuation or emoji. Trailing double spaces create hard line breaks that editors often strip. Setext headings (underlined with === or ---) are easy to miss with a regex. Fenced code blocks can use backticks or tildes, and the fence length matters.

## Example report

```
rofof: file 1: ok - HTML blocks inside Markdown switch the parser into a differe
rofof: file 2: fix - CommonMark and GitHub Flavored Markdown disagree on some lis
rofof: file 3: fix - heading anchors differ between renderers when titles contain
rofof: file 4: ok - trailing double spaces create hard line breaks that editors 
rofof: file 5: warn - setext headings (underlined with === or ---) are easy to mis
rofof: file 6: fix - fenced code blocks can use backticks or tildes, and the fenc
rofof: file 7: ok - HTML blocks inside Markdown switch the parser into a differe
rofof: file 8: ok - CommonMark and GitHub Flavored Markdown disagree on some lis
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity. Findings are sorted so output is stable.

## Changelog

- 0.1.0: first release.
