"""Homework 11, Assignment 2: properties and name mangling."""
import sys


# 1. Public reads normally, protected reads but is internal by convention,
# private raises AttributeError under its plain name.
class Locker:
    def __init__(self):
        self.number = 12
        self._owner = "Ana"
        self.__code = 4321


locker = Locker()
print(locker.number)
print(locker._owner)
try:
    locker.__code
except AttributeError as error:
    print("AttributeError:", error)
print([name for name in dir(locker) if "code" in name])
print(locker._Locker__code)


# 2. A property with no setter is read-only.
class Oven:
    @property
    def serial(self):
        return "OV-100"


oven = Oven()
print(oven.serial)
try:
    oven.serial = "new"
except AttributeError as error:
    print("AttributeError:", error)
print(sys.version.split()[0])


# 3. The setter rejects bad values before anything is stored.
class Speaker:
    def __init__(self):
        self._volume = 5

    @property
    def volume(self):
        return self._volume

    @volume.setter
    def volume(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("volume must be a number")
        if not 0 <= value <= 10:
            raise ValueError("volume must be between 0 and 10")
        self._volume = value

    # 4. Through the property is checked; around it is not.
    def lower_through(self, amount):
        self.volume -= amount

    def lower_around(self, amount):
        self._volume -= amount


speaker = Speaker()
speaker.volume = 7
print(speaker.volume)
for bad in ("loud", 11):
    try:
        speaker.volume = bad
    except (TypeError, ValueError) as error:
        print(type(error).__name__, "- value still", speaker.volume)
try:
    speaker.lower_through(20)
except ValueError as error:
    print("through:", error, "- value still", speaker.volume)
speaker.lower_around(20)
print("around:", speaker.volume)

# Output, Python 3.10.12:
# 12
# Ana
# AttributeError: 'Locker' object has no attribute '__code'
# ['_Locker__code']
# 4321
# OV-100
# AttributeError: can't set attribute 'serial'
# 3.10.12
# 7
# TypeError - value still 7
# ValueError - value still 7
# through: volume must be between 0 and 10 - value still 7
# around: -13
