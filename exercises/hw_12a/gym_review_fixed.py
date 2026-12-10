"""Homework 12a, Assignment 4: the gym code, fixed."""


class Member:
    def __init__(self, name, level=1):
        self.name = name
        self.level = level

    def monthly_fee(self):
        return 40.0


class StudentMember(Member):
    def __init__(self, name, school):
        # Mistake: the child never called the parent's __init__.
        super().__init__(name)
        self.school = school

    # Mistake: the misspelled name added a new method instead of overriding.
    def monthly_fee(self):
        return super().monthly_fee() - 15.0


class TrialMember(Member):
    def __init__(self, name):
        # Mistake: self.level was read before the parent had created it.
        super().__init__(name)
        self.guest_passes = self.level + 2


rina = StudentMember("Rina", "Westside")
print(rina.name)
print(rina.monthly_fee())
print(TrialMember("Ty").guest_passes)

# Output, Python 3.10.12:
# Rina
# 25.0
# 3
