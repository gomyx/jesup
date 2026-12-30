# cunix examples

Worked examples for cunix: each one shows a small input with a crc32 stats problem and the exact report it produces.

## Example 1

```
$ cunix sample1.txt
cunix: digest 1: warn (crc32 stats)
```

Exit status: 1.

## Example 2

```
$ cunix sample2.txt
cunix: digest 2: ok (crc32 stats)
```

Exit status: 0.

## Example 3

```
$ cunix sample3.txt
cunix: digest 3: warn (crc32 stats)
```

Exit status: 1.

