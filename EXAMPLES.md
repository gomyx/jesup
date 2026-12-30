# rapes examples

Worked examples for rapes: each one shows a small input with a jsonl diff problem and the exact report it produces.

## Example 1

```
$ rapes sample1.txt
rapes: line 1: warn (jsonl diff)
```

Exit status: 1.

## Example 2

```
$ rapes sample2.txt
rapes: line 2: fix (jsonl diff)
```

Exit status: 1.

## Example 3

```
$ rapes sample3.txt
rapes: line 3: ok (jsonl diff)
```

Exit status: 0.

