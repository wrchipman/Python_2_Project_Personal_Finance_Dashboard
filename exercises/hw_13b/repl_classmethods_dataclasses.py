"""Homework 13b, Assignment 2: class methods, names-only checks, dataclasses."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


# 1.
class Appliance(ABC):
    @abstractmethod
    def power_on(self): ...

    @abstractmethod
    def status(self): ...


class Kettle(Appliance):
    def power_on(self):
        return "on"

    def status(self):
        return "ok"


kettle = Kettle()

# 2.
print("2:", isinstance(kettle, Kettle), isinstance(kettle, Appliance),
      isinstance(kettle, object))


# 3.
class Appliance(ABC):
    @abstractmethod
    def power_on(self): ...

    @abstractmethod
    def status(self): ...

    @classmethod
    @abstractmethod
    def from_label(cls, label): ...


class Kettle(Appliance):
    def power_on(self):
        return "on"

    def status(self):
        return "ok"

    @classmethod
    def from_label(cls, label):
        return cls()


print("3:", type(Kettle()).__name__, "builds")

# 4. Swapped decorators fail at class definition.
try:
    class Wrong(ABC):
        @abstractmethod
        @classmethod
        def from_label(cls, label): ...
except AttributeError as error:
    print("4:", error)


# 5. SmartKettle inherits every required method from Kettle.
class SmartKettle(Kettle):
    pass


print("5:", isinstance(SmartKettle(), Appliance))


# 6. Accepted: Python checks that the name exists, not what kind it is.
class Odd(Appliance):
    def power_on(self):
        return "on"

    def status(self):
        return "ok"

    def from_label(self, label):
        return self


print("6:", type(Odd()).__name__, "builds")

# 7.
try:
    @dataclass
    class Gadget:
        name: str
        parts: list = []
except ValueError as error:
    print("7:", error)


@dataclass
class Gadget:
    name: str
    parts: list = field(default_factory=list)


first, second = Gadget("one"), Gadget("two")
first.parts.append("gear")
print("7:", first, second)


# 8. frozen=True blocks assignment. The key still fails here, because the hash
# is built from every field and a list cannot be hashed.
@dataclass(frozen=True)
class Gadget:
    name: str
    parts: list = field(default_factory=list)


gadget = Gadget("one")
try:
    gadget.name = "other"
except AttributeError as error:
    print("8:", type(error).__name__, error)
try:
    {gadget: 1}
except TypeError as error:
    print("8:", error)

# Output, Python 3.10.12:
# 2: True True True
# 3: Kettle builds
# 4: attribute '__isabstractmethod__' of 'classmethod' objects is not writable
# 5: True
# 6: Odd builds
# 7: mutable default <class 'list'> for field parts is not allowed: use default_factory
# 7: Gadget(name='one', parts=['gear']) Gadget(name='two', parts=[])
# 8: FrozenInstanceError cannot assign to field 'name'
# 8: unhashable type: 'list'
