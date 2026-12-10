trips = [{"city": "Oslo", "days": 3}, {"city": "Lima", "days": 5}]

def get_city(trip):
    return trip["city"]

def count_days(trip):
    return trip["days"]

def add_flag(trip):
    return {**trip, "long": trip["days"] > 4}

def apply_to_each(items, fn):
    results = []
    for item in items:
        results.append(fn(item))
    return results

cities = apply_to_each(trips, get_city)
counts = apply_to_each(trips, count_days)
flagged = list(map(add_flag, trips))

print(cities)
print(counts)
print(trips)
print(flagged)

# Output, Python 3.10.12:
# ['Oslo', 'Lima']
# [3, 5]
# [{'city': 'Oslo', 'days': 3}, {'city': 'Lima', 'days': 5}]
# [{'city': 'Oslo', 'days': 3, 'long': False}, {'city': 'Lima', 'days': 5, 'long': True}]
