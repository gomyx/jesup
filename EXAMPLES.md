# qavaf examples

Worked examples for qavaf: each one shows a small input with a fnv1a lint problem and the exact report it produces.

## Example 1

```
$ qavaf sample1.txt
qavaf: digest 1: warn (fnv1a lint)
```

Exit status: 1.

## Example 2

```
$ qavaf sample2.txt
qavaf: digest 2: ok (fnv1a lint)
```

Exit status: 0.

## Example 3

```
$ qavaf sample3.txt
qavaf: digest 3: fix (fnv1a lint)
```

Exit status: 1.

