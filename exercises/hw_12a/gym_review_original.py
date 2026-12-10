class Member:
    def __init__(self, name, level=1):
        self.name = name
        self.level = level

    def monthly_fee(self):
        return 40.0


class StudentMember(Member):
    def __init__(self, name, school):
        self.school = school

    def montly_fee(self):
        return super().monthly_fee() - 15.0


class TrialMember(Member):
    def __init__(self, name):
        self.guest_passes = self.level + 2
        super().__init__(name)


rina = StudentMember("Rina", "Westside")
print(rina.name)
print(rina.monthly_fee())
print(TrialMember("Ty").guest_passes)
