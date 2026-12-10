"""Homework 9b, Assignment 2: shared data in action."""


class Drone:
    max_altitude = 100
    drone_count = 0

    def __init__(self, callsign):
        self.callsign = callsign
        Drone.drone_count += 1


def altitudes(drones):
    print([d.max_altitude for d in drones])


# 1. One copy lives on the class, and every object finds it there.
fleet = [Drone("a"), Drone("b"), Drone("c")]
print(Drone.drone_count)
altitudes(fleet)

# 2. Assigning through the class changes what everyone sees. Assigning through
# an object creates an instance attribute that shadows it for that object only.
Drone.max_altitude = 150
altitudes(fleet)
fleet[0].max_altitude = 80
altitudes(fleet)
print(Drone.max_altitude)


# 3. self.drone_count += 1 reads the class value, then writes an instance one.
class SelfCountingDrone:
    drone_count = 0

    def __init__(self):
        self.drone_count += 1


fleet = [SelfCountingDrone() for _ in range(3)]
print(SelfCountingDrone.drone_count, [d.drone_count for d in fleet])


# 4. A list on the class is shared; a list made in __init__ is per object.
class SharedLog:
    log = []

    def note(self, text):
        self.log.append(text)


first, second = SharedLog(), SharedLog()
first.note("takeoff")
print(second.log)


class OwnLog:
    def __init__(self):
        self.log = []

    def note(self, text):
        self.log.append(text)


first, second = OwnLog(), OwnLog()
first.note("takeoff")
print(second.log)

# Output, Python 3.10.12:
# 3
# [100, 100, 100]
# [150, 150, 150]
# [80, 150, 150]
# 150
# 0 [1, 1, 1]
# ['takeoff']
# []
