# momuk examples

Worked examples for momuk: each one shows a small input with a nonce watch problem and the exact report it produces.

## Example 1

```
$ momuk sample1.txt
momuk: digest 1: ok (nonce watch)
```

Exit status: 0.

## Example 2

```
$ momuk sample2.txt
momuk: digest 2: ok (nonce watch)
```

Exit status: 0.

## Example 3

```
$ momuk sample3.txt
momuk: digest 3: fix (nonce watch)
```

Exit status: 1.

