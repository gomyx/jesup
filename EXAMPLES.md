# tobez examples

Worked examples for tobez: each one shows a small input with a dedup audit problem and the exact report it produces.

## Example 1

```
$ tobez sample1.txt
tobez: line 1: warn (dedup audit)
```

Exit status: 1.

## Example 2

```
$ tobez sample2.txt
tobez: line 2: fix (dedup audit)
```

Exit status: 1.

## Example 3

```
$ tobez sample3.txt
tobez: line 3: warn (dedup audit)
```

Exit status: 1.

