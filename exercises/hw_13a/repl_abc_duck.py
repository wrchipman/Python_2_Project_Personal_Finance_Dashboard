"""Homework 13a, Assignment 2: ABC build errors and duck typing."""
from abc import ABC, abstractmethod


# 1.
class Appliance(ABC):
    @abstractmethod
    def power_on(self): ...

    @abstractmethod
    def status(self): ...


try:
    Appliance()
except TypeError as error:
    print("1:", error)


# 2. The message names the method still missing.
class Lamp(Appliance):
    def power_on(self):
        return "lamp on"


try:
    Lamp()
except TypeError as error:
    print("2:", error)


# 3.
class Kettle(Appliance):
    def power_on(self):
        return "kettle on"

    def status(self):
        return "heating"


kettle = Kettle()
print("3:", kettle.power_on(), "/", kettle.status())


# 4. self is a Kettle at run time, so self.status() finds Kettle's method.
def describe(self):
    return "status: " + self.status()


Appliance.describe = describe
print("4:", kettle.describe())


# 5. No shared parent is needed; only the method name matters.
class Radio:
    def power_on(self):
        print("radio on")


class Heater:
    def power_on(self):
        print("heater on")


for item in [Radio(), Heater()]:
    item.power_on()


# 6. The error comes at call time, after the earlier items have run.
class Brick:
    pass


try:
    for item in [Radio(), Heater(), Brick()]:
        item.power_on()
except AttributeError as error:
    print("6:", error)

# Output, Python 3.10.12:
# 1: Can't instantiate abstract class Appliance with abstract methods power_on, status
# 2: Can't instantiate abstract class Lamp with abstract method status
# 3: kettle on / heating
# 4: status: heating
# radio on
# heater on
# radio on
# heater on
# 6: 'Brick' object has no attribute 'power_on'
