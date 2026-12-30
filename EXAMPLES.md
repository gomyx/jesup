# sevub examples

Worked examples for sevub: each one shows a small input with a sha256 diff problem and the exact report it produces.

## Example 1

```
$ sevub sample1.txt
sevub: digest 1: warn (sha256 diff)
```

Exit status: 1.

## Example 2

```
$ sevub sample2.txt
sevub: digest 2: fix (sha256 diff)
```

Exit status: 1.

## Example 3

```
$ sevub sample3.txt
sevub: digest 3: fix (sha256 diff)
```

Exit status: 1.

