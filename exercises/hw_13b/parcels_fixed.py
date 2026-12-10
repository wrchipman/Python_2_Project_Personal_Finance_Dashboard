"""Homework 13b, Assignment 4: the three blocks, fixed."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


# Block A
class Parcel(ABC):
    @classmethod
    @abstractmethod
    def from_code(cls, code): ...


# Block B
@dataclass
class Shipment:
    code: str
    parcels: list[str] = field(default_factory=list)


# Block C
@dataclass(frozen=True)
class Label:
    text: str

    def __post_init__(self):
        object.__setattr__(self, "text", self.text.strip().upper())


print(Shipment("S1"))
print(Label("  fragile "))

# Output, Python 3.10.12:
# Shipment(code='S1', parcels=[])
# Label(text='FRAGILE')
