# Block A
from abc import ABC, abstractmethod


class Parcel(ABC):
    @abstractmethod
    def weight(self): ...

    @abstractmethod
    def label(self): ...


class Box(Parcel):
    def weight(self):
        return 2


crate = Box()


# Block B
def label_all(parcels):
    for p in parcels:
        if isinstance(p, Box):
            print(p.box_label())
        elif isinstance(p, Crate):
            print(p.crate_label())


# Block C
class Envelope:
    def weight(self):
        return 1


class Sack:
    def mass(self):
        return 5


for p in [Envelope(), Sack(), Envelope()]:
    print(p.weight())
