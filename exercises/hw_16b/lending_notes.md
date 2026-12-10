# Homework 16b, Assignment 3: pdb session and summary

Session on Python 3.10.12 with `breakpoint()` as the first line of `can_lend`.
Commands, in order: `p on_shelf, wanted`, `n`, `p left`, `p left < 0`,
`p left >= 0`, `q`. Typed commands do not echo because they were piped in.

```
> lending.py(3)can_lend()
-> left = on_shelf - wanted
(Pdb) (5, 2)
(Pdb) > lending.py(4)can_lend()
-> return left < 0
(Pdb) 3
(Pdb) False
(Pdb) True
(Pdb)
```

## Summary

At the first stop both arguments were right (5 and 2). After one `n` the program
sat on the return line with `left` equal to 3, which is also right. Evaluating
the two conditions there gave False for `left < 0` and True for `left >= 0`, so
the comparison in the return line was the bug.

With print() this would have taken an edit and a rerun for each new question.
In pdb every value and both candidate conditions were checked in one paused
run, with no print lines to remove afterwards.

The VS Code part is interactive and has no file here. It reaches the same
finding.
