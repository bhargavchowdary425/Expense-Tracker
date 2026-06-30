"""Insert demo data for quick testing and screenshots."""

from __future__ import annotations

from database import fetch_one, initialize_database
from budget import set_budget
from category import get_category_by_name
from transaction import add_transaction


def category_id(name: str) -> int:
    row = get_category_by_name(name)
    if not row:
        raise RuntimeError(f"Missing category: {name}")
    return int(row["category_id"])


def seed() -> None:
    initialize_database()
    if fetch_one("SELECT transaction_id FROM transactions LIMIT 1"):
        print("Demo data already exists.")
        return
    add_transaction("2026-06-01", "Income", category_id("Salary"), "45000", "Monthly salary")
    add_transaction("2026-06-04", "Expense", category_id("Rent"), "12000", "House rent")
    add_transaction("2026-06-06", "Expense", category_id("Food"), "2800", "Groceries")
    add_transaction("2026-06-10", "Expense", category_id("Transport"), "1500", "Fuel")
    add_transaction("2026-06-18", "Income", category_id("Freelance"), "6000", "Website work")
    add_transaction("2026-06-22", "Expense", category_id("Shopping"), "3500", "Clothes")
    set_budget("2026-06", "22000")
    print("Demo data inserted.")


if __name__ == "__main__":
    seed()
