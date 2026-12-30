# qikub examples

Worked examples for qikub: each one shows a small input with a etag count problem and the exact report it produces.

## Example 1

```
$ qikub sample1.txt
qikub: digest 1: ok (etag count)
```

Exit status: 0.

## Example 2

```
$ qikub sample2.txt
qikub: digest 2: fix (etag count)
```

Exit status: 1.

## Example 3

```
$ qikub sample3.txt
qikub: digest 3: warn (etag count)
```

Exit status: 1.

