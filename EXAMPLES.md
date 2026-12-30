# cikaq examples

Worked examples for cikaq: each one shows a small input with a cidr watch problem and the exact report it produces.

## Example 1

```
$ cikaq sample1.txt
cikaq: record 1: warn (cidr watch)
```

Exit status: 1.

## Example 2

```
$ cikaq sample2.txt
cikaq: record 2: ok (cidr watch)
```

Exit status: 0.

## Example 3

```
$ cikaq sample3.txt
cikaq: record 3: fix (cidr watch)
```

Exit status: 1.

