# masij examples

Worked examples for masij: each one shows a small input with a null watch problem and the exact report it produces.

## Example 1

```
$ masij sample1.txt
masij: row 1: warn (null watch)
```

Exit status: 1.

## Example 2

```
$ masij sample2.txt
masij: row 2: ok (null watch)
```

Exit status: 0.

## Example 3

```
$ masij sample3.txt
masij: row 3: fix (null watch)
```

Exit status: 1.

