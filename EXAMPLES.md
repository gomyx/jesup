# danep examples

Worked examples for danep: each one shows a small input with a sha1 fix problem and the exact report it produces.

## Example 1

```
$ danep sample1.txt
danep: digest 1: warn (sha1 fix)
```

Exit status: 1.

## Example 2

```
$ danep sample2.txt
danep: digest 2: fix (sha1 fix)
```

Exit status: 1.

## Example 3

```
$ danep sample3.txt
danep: digest 3: warn (sha1 fix)
```

Exit status: 1.

