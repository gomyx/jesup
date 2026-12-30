# vifag examples

Worked examples for vifag: each one shows a small input with a cidr diff problem and the exact report it produces.

## Example 1

```
$ vifag sample1.txt
vifag: record 1: ok (cidr diff)
```

Exit status: 0.

## Example 2

```
$ vifag sample2.txt
vifag: record 2: ok (cidr diff)
```

Exit status: 0.

## Example 3

```
$ vifag sample3.txt
vifag: record 3: warn (cidr diff)
```

Exit status: 1.

