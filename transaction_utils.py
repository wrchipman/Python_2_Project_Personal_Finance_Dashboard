"""Higher order function utilities for working with transaction data.

Functions in this module operate on the transaction dictionary shape:
    {
        "category": str,
        "amount": float,
        "type": "Income" | "Expense",
        "description": str,
        "date": str,
    }
This is the same shape the Transaction class will formalize starting
in Lesson 10.
"""

from functools import reduce


def total_amounts(transactions: list[dict]) -> float:
    """Sum the amount of all Income transactions.

    Args:
        transactions: A list of transaction dictionaries.

    Returns:
        The sum of "amount" for every transaction where "type" is
        "Income". Returns 0.0 if there are no Income transactions.
    """
    income_only = filter(lambda t: t.get("type") == "Income", transactions)
    return reduce(lambda total, t: total + t["amount"], income_only, 0.0)


def normalize_descriptions(transactions: list[dict]) -> list[dict]:
    """Return a new list with each transaction's description cleaned up.

    Args:
        transactions: A list of transaction dictionaries.

    Returns:
        A new list of new dictionaries where "description" has been
        stripped of surrounding whitespace and title-cased. The
        original list and its dictionaries are not modified.
    """
    def clean(transaction: dict) -> dict:
        updated = dict(transaction)
        updated["description"] = updated.get("description", "").strip().title()
        return updated

    return list(map(clean, transactions))


if __name__ == "__main__":
    sample_transactions = [
        {"category": "Salary", "amount": 3000.00, "type": "Income", "description": "  monthly salary  ", "date": "2026-01-01"},
        {"category": "Groceries", "amount": 85.40, "type": "Expense", "description": "weekly groceries", "date": "2026-01-03"},
        {"category": "Freelance", "amount": 450.00, "type": "Income", "description": "  side project payment", "date": "2026-01-05"},
        {"category": "Rent", "amount": 1200.00, "type": "Expense", "description": "monthly rent", "date": "2026-01-01"},
        {"category": "groceries", "amount": 32.10, "type": "Expense", "description": "snacks and drinks  ", "date": "2026-01-08"},
        {"category": "Utilities", "amount": 95.00, "type": "Expense", "description": "electric bill", "date": "2026-01-10"},
    ]

    print(total_amounts(sample_transactions))

    normalized = normalize_descriptions(sample_transactions)
    print(normalized[0]["description"])
    print(sample_transactions[0]["description"])