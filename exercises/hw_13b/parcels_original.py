# Block A
from abc import ABC, abstractmethod


class Parcel(ABC):
    @abstractmethod
    @classmethod
    def from_code(cls, code): ...


# Block B
from dataclasses import dataclass


@dataclass
class Shipment:
    code: str
    parcels: list[str] = []


# Block C
from dataclasses import dataclass


@dataclass(frozen=True)
class Label:
    text: str

    def __post_init__(self):
        self.text = self.text.strip().upper()
