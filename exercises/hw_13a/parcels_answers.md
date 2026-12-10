# Homework 13a, Assignment 4: three bugs in a parcel family

| Block | What goes wrong | When | Fix |
|---|---|---|---|
| A | `Box` never defines `label`, so `Box()` raises TypeError | When the object is built | Give `Box` a `label` method |
| B | The new `Pallet` matches no branch and is silently skipped | Never as an error | Replace the chain with `print(p.label())` and give every class `label` |
| C | `Sack` has `mass`, not `weight`: one `1` prints, then AttributeError | When the method is called | Rename `mass` to `weight` |

The blocks are one file in `parcels_original.py`, which stops at Block A. Run
each block on its own to see the other two.
