# zorif examples

Worked examples for zorif: each one shows a small input with a etag audit problem and the exact report it produces.

## Example 1

```
$ zorif sample1.txt
zorif: digest 1: fix (etag audit)
```

Exit status: 1.

## Example 2

```
$ zorif sample2.txt
zorif: digest 2: ok (etag audit)
```

Exit status: 0.

## Example 3

```
$ zorif sample3.txt
zorif: digest 3: ok (etag audit)
```

Exit status: 0.

