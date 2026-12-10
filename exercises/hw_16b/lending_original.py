def can_lend(on_shelf, wanted):
    left = on_shelf - wanted
    return left < 0


print(can_lend(5, 2))
print(can_lend(2, 5))
