"""Homework 1b, Assignment 1: lists and aliases."""

tasks = ["email", "laundry", "groceries", "workout", "reading"]

# 1. First, last, and the middle three
print(tasks[0], tasks[-1], tasks[1:4])

# 2. Add, insert, remove, pop
tasks.append("cooking")
print(tasks)
tasks.insert(1, "banking")
print(tasks)
tasks.remove("laundry")
print(tasks)
tasks.pop()
print(tasks)

# 3. Alias versus copy. The alias changed the original, because both names
# point at the same list; the copy is a separate list.
alias = tasks
copy = tasks.copy()
alias.append("via alias")
copy.append("via copy")
print(tasks)
print(alias)
print(copy)

# 4. sorted() builds a new list; .sort() changes the list and returns None.
print(sorted(tasks))
print(tasks)
print(tasks.sort())

# 5. The last valid index is len(tasks) - 1, because counting starts at 0.
try:
    tasks[10]
except IndexError as error:
    print("IndexError:", error)
print("last valid index:", len(tasks) - 1)

# Output, Python 3.10.12:
# email reading ['laundry', 'groceries', 'workout']
# ['email', 'laundry', 'groceries', 'workout', 'reading', 'cooking']
# ['email', 'banking', 'laundry', 'groceries', 'workout', 'reading', 'cooking']
# ['email', 'banking', 'groceries', 'workout', 'reading', 'cooking']
# ['email', 'banking', 'groceries', 'workout', 'reading']
# ['email', 'banking', 'groceries', 'workout', 'reading', 'via alias']
# ['email', 'banking', 'groceries', 'workout', 'reading', 'via alias']
# ['email', 'banking', 'groceries', 'workout', 'reading', 'via copy']
# ['banking', 'email', 'groceries', 'reading', 'via alias', 'workout']
# ['email', 'banking', 'groceries', 'workout', 'reading', 'via alias']
# None
# IndexError: list index out of range
# last valid index: 5
