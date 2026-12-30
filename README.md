# maber

maber now covers dolarok, dozerel and daritaz, and it is still the one small tool for this job that is easy to read and test.

maber: compact md utility for list sort (typescript)


## Links

- [Releases](https://github.com/gomyx/jesup/releases) and [wiki](https://github.com/gomyx/jesup/wiki)

## Why

Two details cause most bugs here. First, heading anchors differ between renderers when titles contain punctuation or emoji. Second, fenced code blocks can use backticks or tildes, and the fence length matters.

## Install

```sh
npm install github:gomyx/jesup
```

No runtime dependencies. Tested with Node 20+.

## Usage

```sh
npx maber input.md
```

Or from code:

```ts
import { run } from "./index";

const status = run(["--strict", "data.md"]);
console.log(status);
```

Exit status is 0 when every file passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--stdin` | read from standard input instead of a file |
| `--quiet` | print nothing, only set the exit code |

## Edge cases it handles

- HTML blocks inside Markdown switch the parser into a different mode.
- Trailing double spaces create hard line breaks that editors often strip.
- Setext headings (underlined with === or ---) are easy to miss with a regex.
- CommonMark and GitHub Flavored Markdown disagree on some list and table edge cases.

## FAQ

**What about very large inputs?**
It streams files where the format allows, so memory stays roughly flat.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.


## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Heading anchors differ between renderers when titles contain punctuation or emoji. Fenced code blocks can use backticks or tildes, and the fence length matters. HTML blocks inside Markdown switch the parser into a different mode. Trailing double spaces create hard line breaks that editors often strip. Setext headings (underlined with === or ---) are easy to miss with a regex. CommonMark and GitHub Flavored Markdown disagree on some list and table edge cases.

## Example report

```
maber: file 1: warn - heading anchors differ between renderers when titles contain
maber: file 2: ok - fenced code blocks can use backticks or tildes, and the fenc
maber: file 3: warn - HTML blocks inside Markdown switch the parser into a differe
maber: file 4: ok - trailing double spaces create hard line breaks that editors 
maber: file 5: ok - setext headings (underlined with === or ---) are easy to mis
```

## Testing

The test suite feeds each edge case above through the index.ts entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
