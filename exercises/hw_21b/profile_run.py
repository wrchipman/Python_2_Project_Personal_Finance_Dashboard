"""Synthetic-data profiling harness for Dashboard's monthly reporting path.

Not part of the shipped application — excluded from the repo via
.gitignore. Populates a Dashboard entirely in memory (no file I/O)
and exercises iter_monthly_summaries()/display_monthly_report() so
cProfile measures reporting performance in isolation.
"""

import random
from datetime import date, timedelta

from dashboard import Dashboard, Account, Transaction, Category

CATEGORIES = [
    ("Salary", "income"),
    ("Freelance", "income"),
    ("Groceries", "expense"),
    ("Rent", "expense"),
    ("Utilities", "expense"),
    ("Dining Out", "expense"),
    ("Transport", "expense"),
    ("Entertainment", "expense"),
]

TRANSACTION_COUNT = 5000
DAY_WINDOW = 730  # two years


def build_dashboard() -> Dashboard:
    """Build a Dashboard populated with synthetic in-memory data.

    Returns:
        A Dashboard with one Account, one Category per entry in
        CATEGORIES, and TRANSACTION_COUNT synthetic Transactions
        spread across a two-year window. No file I/O occurs.
    """
    dashboard = Dashboard()
    dashboard.add_account(Account("Everyday Checking", "checking", 5000.00))

    for name, category_type in CATEGORIES:
        dashboard.add_category(Category(name, category_type))

    start_date = date.today() - timedelta(days=DAY_WINDOW)
    category_names = [name for name, _ in CATEGORIES]

    for _ in range(TRANSACTION_COUNT):
        amount = round(random.uniform(5.0, 2000.0), 2)
        offset_days = random.randint(0, DAY_WINDOW)
        transaction_date = start_date + timedelta(days=offset_days)
        category = random.choice(category_names)

        transaction = Transaction(
            amount=amount,
            date=transaction_date.strftime(Transaction.DATE_FORMAT),
            category=category,
            account_name="Everyday Checking",
            description="synthetic data",
        )
        dashboard.add_transaction(transaction)

    return dashboard


def main() -> None:
    """Build the synthetic dashboard and exercise the full reporting path."""
    dashboard = build_dashboard()
    list(dashboard.iter_monthly_summaries())
    dashboard.display_monthly_report()


if __name__ == "__main__":
    main()