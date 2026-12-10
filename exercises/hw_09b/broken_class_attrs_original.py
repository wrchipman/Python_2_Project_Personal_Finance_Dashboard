class Scoreboard:
    games = 0

    def __init__(self, team):
        self.team = team
        self.games += 1


class Garage:
    cars = []

    def __init__(self, address):
        self.address = address

    def park(self, plate):
        self.cars.append(plate)


class Pool:
    depth = 150

    def __init__(self, name):
        self.name = name

    def set_depth(self, new_depth):
        self.depth = new_depth
