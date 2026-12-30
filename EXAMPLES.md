# tireq examples

Worked examples for tireq: each one shows a small input with a err count problem and the exact report it produces.

## Example 1

```
$ tireq sample1.txt
tireq: line 1: warn (err count)
```

Exit status: 1.

## Example 2

```
$ tireq sample2.txt
tireq: line 2: fix (err count)
```

Exit status: 1.

## Example 3

```
$ tireq sample3.txt
tireq: line 3: ok (err count)
```

Exit status: 0.

