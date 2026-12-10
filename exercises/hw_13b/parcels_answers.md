# Homework 13b, Assignment 4: three bugs in a parcel family

| Block | What goes wrong | When | Fix |
|---|---|---|---|
| A | Decorators are reversed: AttributeError | At class definition | Put `@classmethod` above `@abstractmethod` |
| B | A list as a field default: ValueError | At class definition | `field(default_factory=list)` |
| C | Assigning to a frozen field: FrozenInstanceError | When an object is built | `object.__setattr__(self, "text", ...)` |
