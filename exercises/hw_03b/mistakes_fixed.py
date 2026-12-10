from functools import reduce

orders = [
    {"item": "tea", "qty": 2},
    {"item": "jam", "qty": 1},
    {"item": "rye", "qty": 3},
]

def check_big(order):
    return order["qty"] > 1

def add_qty(total, order):
    return total + order["qty"]

def make_at_least(limit):
    def test(order):
        return order["qty"] >= limit
    return test

a = list(filter(check_big, orders))
b = reduce(add_qty, orders, 0)
c = list(filter(make_at_least(3), orders))

print(a)
print(b)
print(c)

# Output, Python 3.10.12:
# [{'item': 'tea', 'qty': 2}, {'item': 'rye', 'qty': 3}]
# 6
# [{'item': 'rye', 'qty': 3}]
