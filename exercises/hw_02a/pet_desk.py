"""Homework 2a, Assignment 3: pet boarding desk."""


def book_stay(pet, nights=2, kennel="A", *, medication=False):
    stay = f"{pet}: {nights} nights, kennel {kennel}"
    if medication:
        stay += ", medication"
    return stay


def add_remark(text, remarks=None):
    if remarks is None:
        remarks = []
    remarks.append(text)
    return remarks


def pet_card(owner, *pets, **details):
    return f"{owner}: {', '.join(pets)} ({len(details)} details)"


print(book_stay("Biscuit"))
print(book_stay("Nori", 5, medication=True))
print(book_stay("Pip", kennel="C"))
print(add_remark("likes blankets"))
print(add_remark("no chicken"))
print(add_remark("shy", []))
print(pet_card("Dara", "Biscuit", "Nori", phone="555-0148", vip=True))
print(pet_card("Lee", "Pip"))

# Expected error: TypeError, because medication is keyword-only.
# book_stay("Pip", 2, "A", True)

# Output, Python 3.10.12:
# Biscuit: 2 nights, kennel A
# Nori: 5 nights, kennel A, medication
# Pip: 2 nights, kennel C
# ['likes blankets']
# ['no chicken']
# ['shy']
# Dara: Biscuit, Nori (2 details)
# Lee: Pip (0 details)
