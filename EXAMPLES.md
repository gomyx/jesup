# lotow examples

Worked examples for lotow: each one shows a small input with a field fix problem and the exact report it produces.

## Example 1

```
$ lotow sample1.txt
lotow: line 1: ok (field fix)
```

Exit status: 0.

## Example 2

```
$ lotow sample2.txt
lotow: line 2: fix (field fix)
```

Exit status: 1.

## Example 3

```
$ lotow sample3.txt
lotow: line 3: warn (field fix)
```

Exit status: 1.

