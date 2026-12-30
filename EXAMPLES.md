# pelad examples

Worked examples for pelad: each one shows a small input with a dotenv diff problem and the exact report it produces.

## Example 1

```
$ pelad sample1.txt
pelad: variable 1: ok (dotenv diff)
```

Exit status: 0.

## Example 2

```
$ pelad sample2.txt
pelad: variable 2: ok (dotenv diff)
```

Exit status: 0.

## Example 3

```
$ pelad sample3.txt
pelad: variable 3: warn (dotenv diff)
```

Exit status: 1.

