# qubof examples

Worked examples for qubof: each one shows a small input with a ansi lint problem and the exact report it produces.

## Example 1

```
$ qubof sample1.txt
qubof: line 1: fix (ansi lint)
```

Exit status: 1.

## Example 2

```
$ qubof sample2.txt
qubof: line 2: ok (ansi lint)
```

Exit status: 0.

## Example 3

```
$ qubof sample3.txt
qubof: line 3: fix (ansi lint)
```

Exit status: 1.

