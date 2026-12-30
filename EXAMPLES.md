# ceraf examples

Worked examples for ceraf: each one shows a small input with a secret stats problem and the exact report it produces.

## Example 1

```
$ ceraf sample1.txt
ceraf: variable 1: ok (secret stats)
```

Exit status: 0.

## Example 2

```
$ ceraf sample2.txt
ceraf: variable 2: warn (secret stats)
```

Exit status: 1.

## Example 3

```
$ ceraf sample3.txt
ceraf: variable 3: fix (secret stats)
```

Exit status: 1.

