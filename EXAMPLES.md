# huluw examples

Worked examples for huluw: each one shows a small input with a spring lint problem and the exact report it produces.

## Example 1

```
$ huluw sample1.txt
huluw: expression 1: ok (spring lint)
```

Exit status: 0.

## Example 2

```
$ huluw sample2.txt
huluw: expression 2: warn (spring lint)
```

Exit status: 1.

## Example 3

```
$ huluw sample3.txt
huluw: expression 3: fix (spring lint)
```

Exit status: 1.

