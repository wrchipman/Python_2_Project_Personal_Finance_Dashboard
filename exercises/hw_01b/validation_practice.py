"""Homework 1b, Assignment 3 Part B: input validation loops."""


def get_valid_quantity():
    while True:
        text = input("Quantity: ").strip()
        try:
            quantity = float(text)
        except ValueError:
            print("That is not a number.")
            continue
        if quantity <= 0:
            print("The number must be positive.")
            continue
        return quantity


def get_valid_menu_choice(options):
    lowered = [option.lower() for option in options]
    while True:
        choice = input("Choice: ").strip().lower()
        if not choice:
            print("Please enter something.")
        elif choice in lowered:
            return choice
        else:
            print("That is not one of the choices.")


def get_valid_date():
    while True:
        text = input("Date (YYYY-MM-DD): ").strip()
        parts = text.split("-")
        if (len(parts) == 3 and all(part.isdigit() for part in parts)
                and [len(part) for part in parts] == [4, 2, 2]):
            return text
        print("Use the format YYYY-MM-DD.")


if __name__ == "__main__":
    print(get_valid_quantity())
    print(get_valid_menu_choice(["a", "d", "q"]))
    print(get_valid_date())

# Sample run (input: abc, -5, 12.50, blank, x, Q, 2026-1-5, 2026-10-31), Python 3.10.12:
# Quantity: That is not a number.
# Quantity: The number must be positive.
# Quantity: 12.5
# Choice: Please enter something.
# Choice: That is not one of the choices.
# Choice: q
# Date (YYYY-MM-DD): Use the format YYYY-MM-DD.
# Date (YYYY-MM-DD): 2026-10-31
