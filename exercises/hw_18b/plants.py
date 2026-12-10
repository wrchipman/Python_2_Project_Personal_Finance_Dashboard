"""Homework 18b, Assignment 2: a plant catalog saved to disk."""
import json
import os


class PlantFileError(Exception):
    """The plant catalog could not be read or written."""


class Plant:
    def __init__(self, name):
        self.name = name

    def to_dict(self):
        return {"kind": "plant", "name": self.name}

    @classmethod
    def from_dict(cls, record):
        return cls(record["name"])


class Herb(Plant):
    def __init__(self, name, harvest_days):
        super().__init__(name)
        self.harvest_days = harvest_days

    def to_dict(self):
        return {**super().to_dict(), "kind": "herb",
                "harvest_days": self.harvest_days}

    @classmethod
    def from_dict(cls, record):
        return cls(record["name"], record["harvest_days"])


class Succulent(Plant):
    def __init__(self, name, water_days):
        super().__init__(name)
        self.water_days = water_days

    def to_dict(self):
        return {**super().to_dict(), "kind": "succulent",
                "water_days": self.water_days}

    @classmethod
    def from_dict(cls, record):
        return cls(record["name"], record["water_days"])


KINDS = {"plant": Plant, "herb": Herb, "succulent": Succulent}


def build_plant(record):
    return KINDS[record["kind"]].from_dict(record)


def save_plants(plants, path):
    records = [plant.to_dict() for plant in plants]  # before the file opens
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w") as handle:
            json.dump(records, handle, indent=2)
    except OSError as error:
        raise PlantFileError(f"could not write {path}") from error


def load_plants(path):
    try:
        with open(path) as handle:
            records = json.load(handle)
        return [build_plant(record) for record in records]
    except FileNotFoundError:
        return []
    except (OSError, json.JSONDecodeError, KeyError) as error:
        raise PlantFileError(f"could not load {path}") from error


def show_cause(path):
    try:
        load_plants(path)
    except PlantFileError as error:
        print(type(error.__cause__).__name__)


save_plants([Herb("Basil", 30), Succulent("Aloe", 14)], "data/plants.json")
loaded = load_plants("data/plants.json")
print([type(plant).__name__ for plant in loaded])
print(loaded[0].harvest_days + 1, loaded[1].water_days + 1)
print(load_plants("data/nothing.json"))

with open("bad.json", "w") as handle:
    handle.write('[{"kind": "herb"},]')
show_cause("bad.json")
with open("cactus.json", "w") as handle:
    handle.write('[{"kind": "cactus", "name": "Spike"}]')
show_cause("cactus.json")

try:
    save_plants([Herb("Mint", 20), "not a plant"], "data/plants.json")
except AttributeError:
    print("save failed partway;", len(load_plants("data/plants.json")), "kept")
try:
    save_plants([], "data")  # a folder, so the write itself fails
except PlantFileError as error:
    print(type(error.__cause__).__name__)

# Output, Python 3.10.12:
# ['Herb', 'Succulent']
# 31 15
# []
# JSONDecodeError
# KeyError
# save failed partway; 2 kept
# IsADirectoryError
