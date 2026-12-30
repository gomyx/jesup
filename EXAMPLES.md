# jobon examples

Worked examples for jobon: each one shows a small input with a utf8 lint problem and the exact report it produces.

## Example 1

```
$ jobon sample1.txt
jobon: row 1: warn (utf8 lint)
```

Exit status: 1.

## Example 2

```
$ jobon sample2.txt
jobon: row 2: fix (utf8 lint)
```

Exit status: 1.

## Example 3

```
$ jobon sample3.txt
jobon: row 3: warn (utf8 lint)
```

Exit status: 1.

