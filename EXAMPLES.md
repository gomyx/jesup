# hudeb examples

Worked examples for hudeb: each one shows a small input with a entropy guard problem and the exact report it produces.

## Example 1

```
$ hudeb sample1.txt
hudeb: string 1: fix (entropy guard)
```

Exit status: 1.

## Example 2

```
$ hudeb sample2.txt
hudeb: string 2: warn (entropy guard)
```

Exit status: 1.

## Example 3

```
$ hudeb sample3.txt
hudeb: string 3: ok (entropy guard)
```

Exit status: 0.

