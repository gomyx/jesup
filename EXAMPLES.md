# hojib examples

Worked examples for hojib: each one shows a small input with a ansi diff problem and the exact report it produces.

## Example 1

```
$ hojib sample1.txt
hojib: line 1: warn (ansi diff)
```

Exit status: 1.

## Example 2

```
$ hojib sample2.txt
hojib: line 2: warn (ansi diff)
```

Exit status: 1.

## Example 3

```
$ hojib sample3.txt
hojib: line 3: fix (ansi diff)
```

Exit status: 1.

