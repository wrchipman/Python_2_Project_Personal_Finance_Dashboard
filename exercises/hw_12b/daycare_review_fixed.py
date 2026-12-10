"""Homework 12b, Assignment 3: the daycare code, fixed."""


class Pet:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def daily_rate(self):
        return 20.00


class Puppy(Pet):
    def __init__(self, name, age, trainer):
        # Mistake: the child never called the parent's __init__.
        super().__init__(name, age)
        self.trainer = trainer

    def daily_rate(self):
        return super().daily_rate() + 5.00


# Mistake: a kennel has pets, it is not a pet, so it should not inherit.
class Kennel:
    def __init__(self, name):
        self.name = name
        self.guests = []


def count_pets(things):
    total = 0
    for thing in things:
        # Mistake: an exact type check skips every child of Pet.
        if isinstance(thing, Pet):
            total += 1
    return total


rex = Puppy("Rex", 1, "Ana")
print(rex.name)
print(rex.daily_rate())
print(count_pets([Pet("Mo", 4), rex]))
print(isinstance(Kennel("Sunny"), Pet))

# Output, Python 3.10.12:
# Rex
# 25.0
# 2
# False
