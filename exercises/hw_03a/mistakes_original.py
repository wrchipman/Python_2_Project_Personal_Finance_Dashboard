trips = [{"city": "Oslo", "days": 3}, {"city": "Lima", "days": 5}]

def get_city(trip):
    return trip["city"]

def count_days(trip):
    print(trip["days"])

def add_flag(trip):
    trip["long"] = trip["days"] > 4
    return trip

def apply_to_each(items, fn):
    results = []
    for item in items:
        results.append(fn(item))
    return results

cities = apply_to_each(trips, get_city())
counts = apply_to_each(trips, count_days)
flagged = list(map(add_flag, trips))
