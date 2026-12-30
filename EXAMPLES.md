# nosum examples

Worked examples for nosum: each one shows a small input with a jitter watch problem and the exact report it produces.

## Example 1

```
$ nosum sample1.txt
nosum: expression 1: fix (jitter watch)
```

Exit status: 1.

## Example 2

```
$ nosum sample2.txt
nosum: expression 2: warn (jitter watch)
```

Exit status: 1.

## Example 3

```
$ nosum sample3.txt
nosum: expression 3: ok (jitter watch)
```

Exit status: 0.

