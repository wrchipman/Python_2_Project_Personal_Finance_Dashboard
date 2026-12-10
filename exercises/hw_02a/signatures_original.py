def record_visit(name, visits=[]):
    visits.append(name)
    return visits

def book_tour(guide="Sam", visitors, *, group=False):
    ...

def make_badge(name, **options):
    size = options.get("size", "M")
    return f"{name} {size}"
