"""Homework 9b, Assignment 5: three class attribute bugs, fixed."""


# Broken: self.games += 1 creates an instance attribute equal to 1, and
# Scoreboard.games stays 0.
class Scoreboard:
    games = 0

    def __init__(self, team):
        self.team = team
        Scoreboard.games += 1


Scoreboard("red")
Scoreboard("blue")
print(Scoreboard.games)


# Broken: one list lives on the class, so every garage shows the same cars.
class Garage:
    def __init__(self, address):
        self.address = address
        self.cars = []

    def park(self, plate):
        self.cars.append(plate)


north, south = Garage("N"), Garage("S")
north.park("ABC123")
print(north.cars, south.cars)


# Broken: self.depth = ... only shadows the value on that one pool.
class Pool:
    depth = 150

    def __init__(self, name):
        self.name = name

    def set_depth(self, new_depth):
        Pool.depth = new_depth


east, west = Pool("east"), Pool("west")
east.set_depth(200)
print(east.depth, west.depth)

# Output, Python 3.10.12:
# 2
# ['ABC123'] []
# 200 200
