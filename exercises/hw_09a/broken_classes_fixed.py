"""Homework 9a, Assignment 4: three broken classes, fixed."""


# Broken: "target = target" only rebinds the local name, so reading .target
# raises AttributeError.
class Thermostat:
    def __init__(self, room, target=20):
        self.room = room
        self.target = target


print(Thermostat("den").target)
print(Thermostat("hall", 18).target)


# Broken: tick() has no self, so timer.tick() raises TypeError.
class Timer:
    def __init__(self, label):
        self.label = label
        self.seconds = 0

    def tick(self):
        self.seconds += 1


timer = Timer("eggs")
timer.tick()
print(timer.seconds)


# Broken (quietly): the new list goes into a local name, so the basket stays
# empty and add() returns 1 every time.
class Basket:
    def __init__(self):
        self.items = []

    def add(self, fruit):
        self.items = self.items + [fruit]
        return len(self.items)


basket = Basket()
print(basket.add("fig"), basket.add("plum"))
print(basket.items)

# Output, Python 3.10.12:
# 20
# 18
# 1
# 1 2
# ['fig', 'plum']
