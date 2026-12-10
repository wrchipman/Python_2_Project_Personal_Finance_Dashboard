"""Homework 10, Assignment 2: method types in action."""


class Recipe:
    made = 0

    def __init__(self, name, servings):
        self.name = name
        self.servings = servings
        Recipe.made += 1

    def describe(self):
        return f"{self.name} serves {self.servings}"

    @classmethod
    def made_count(cls):
        return cls.made

    @staticmethod
    def is_valid_servings(servings):
        return servings > 0

    @classmethod
    def from_text(cls, line):
        name, servings = line.split(":")
        return cls(name, int(servings))


def attempt(label, call):
    try:
        print(label, "->", call())
    except (TypeError, NameError, AttributeError) as error:
        print(label, "->", f"{type(error).__name__}: {error}")


# 1. Only the instance method fails on the class: there is no object for self.
soup = Recipe("Soup", 4)
attempt("object.describe", lambda: soup.describe())
attempt("class.describe", lambda: Recipe.describe())
attempt("object.made_count", lambda: soup.made_count())
attempt("class.made_count", lambda: Recipe.made_count())
attempt("object.is_valid_servings", lambda: soup.is_valid_servings(2))
attempt("class.is_valid_servings", lambda: Recipe.is_valid_servings(2))

# 2. __init__ counts every recipe on the class.
Recipe.made = 0
Recipe("a", 1), Recipe("b", 2), Recipe("c", 3)
print(Recipe.made_count())


# 3. A static method gets no object; a bare name is not an attribute.
class Broken:
    def __init__(self):
        self.name = "x"

    @staticmethod
    def static_label(self):
        return self.name

    def bare_label(self):
        return name


attempt("static reading self.name", lambda: Broken().static_label())
attempt("name without self", lambda: Broken().bare_label())


class Repaired:
    def __init__(self):
        self.name = "x"

    def static_label(self):
        return self.name

    def bare_label(self):
        return self.name


print(Repaired().static_label(), Repaired().bare_label())


# 4. Recipe(...) always builds a Recipe; cls(...) builds the class you called.
class Dessert(Recipe):
    pass


class Hardcoded(Recipe):
    @classmethod
    def from_text(cls, line):
        name, servings = line.split(":")
        return Recipe(name, int(servings))


class HardcodedChild(Hardcoded):
    pass


print("before:", type(HardcodedChild.from_text("Chili:6")).__name__)
print("after:", type(Dessert.from_text("Chili:6")).__name__)

# Output, Python 3.10.12:
# object.describe -> Soup serves 4
# class.describe -> TypeError: Recipe.describe() missing 1 required positional argument: 'self'
# object.made_count -> 1
# class.made_count -> 1
# object.is_valid_servings -> True
# class.is_valid_servings -> True
# 3
# static reading self.name -> TypeError: Broken.static_label() missing 1 required positional argument: 'self'
# name without self -> NameError: name 'name' is not defined
# x x
# before: Recipe
# after: Dessert
