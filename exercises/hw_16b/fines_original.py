def late_days(due_day, returned_day):
    return returned_day - due_day


def fine_for(due_day, returned_day, daily_fine):
    breakpoint()
    days = late_days(due_day, returned_day)
    fine = days * daily_fine
    return fine


print(fine_for(10, 8, 25))
