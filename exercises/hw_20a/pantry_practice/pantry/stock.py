class Pantry:

    def __init__(self):
        self._items = {}

    def add(self, item, count):
        if count <= 0:
            raise ValueError("count must be positive")
        self._items[item] = self._items.get(item, 0) + count

    def remove(self, item, count):
        if self._items.get(item, 0) < count:
            raise ValueError("not enough stock")
        self._items[item] -= count

    def count_of(self, item):
        return self._items.get(item, 0)
