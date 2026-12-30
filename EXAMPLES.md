# cocug examples

Worked examples for cocug: each one shows a small input with a spf lint problem and the exact report it produces.

## Example 1

```
$ cocug sample1.txt
cocug: record 1: warn (spf lint)
```

Exit status: 1.

## Example 2

```
$ cocug sample2.txt
cocug: record 2: fix (spf lint)
```

Exit status: 1.

## Example 3

```
$ cocug sample3.txt
cocug: record 3: ok (spf lint)
```

Exit status: 0.

