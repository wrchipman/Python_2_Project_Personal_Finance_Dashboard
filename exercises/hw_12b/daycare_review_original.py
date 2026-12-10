class Pet:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def daily_rate(self):
        return 20.00


class Puppy(Pet):
    def __init__(self, name, age, trainer):
        self.trainer = trainer

    def daily_rate(self):
        return super().daily_rate() + 5.00


class Kennel(Pet):
    def __init__(self, name):
        super().__init__(name, 0)
        self.guests = []


def count_pets(things):
    total = 0
    for thing in things:
        if type(thing) == Pet:
            total += 1
    return total


rex = Puppy("Rex", 1, "Ana")
print(rex.name)
print(rex.daily_rate())
print(count_pets([Pet("Mo", 4), rex]))
print(isinstance(Kennel("Sunny"), Pet))
