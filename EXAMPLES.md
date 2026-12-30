# sedil examples

Worked examples for sedil: each one shows a small input with a gzip guard problem and the exact report it produces.

## Example 1

```
$ sedil sample1.txt
sedil: request 1: warn (gzip guard)
```

Exit status: 1.

## Example 2

```
$ sedil sample2.txt
sedil: request 2: fix (gzip guard)
```

Exit status: 1.

## Example 3

```
$ sedil sample3.txt
sedil: request 3: warn (gzip guard)
```

Exit status: 1.

