# fenoq examples

Worked examples for fenoq: each one shows a small input with a keepalive score problem and the exact report it produces.

## Example 1

```
$ fenoq sample1.txt
fenoq: request 1: ok (keepalive score)
```

Exit status: 0.

## Example 2

```
$ fenoq sample2.txt
fenoq: request 2: warn (keepalive score)
```

Exit status: 1.

## Example 3

```
$ fenoq sample3.txt
fenoq: request 3: fix (keepalive score)
```

Exit status: 1.

