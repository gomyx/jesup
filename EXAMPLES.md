# luwoz examples

Worked examples for luwoz: each one shows a small input with a link lint problem and the exact report it produces.

## Example 1

```
$ luwoz sample1.txt
luwoz: file 1: warn (link lint)
```

Exit status: 1.

## Example 2

```
$ luwoz sample2.txt
luwoz: file 2: fix (link lint)
```

Exit status: 1.

## Example 3

```
$ luwoz sample3.txt
luwoz: file 3: ok (link lint)
```

Exit status: 0.

