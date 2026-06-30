"""Budget tracking operations."""

from __future__ import annotations

from database import execute, fetch_all, fetch_one
from utils import require_amount, require_month


def set_budget(month: str, amount: str) -> int:
    month = require_month(month)
    amount_value = require_amount(amount, "Budget amount")
    existing = fetch_one("SELECT budget_id FROM budgets WHERE month = ?", (month,))
    if existing:
        execute("UPDATE budgets SET amount = ? WHERE month = ?", (amount_value, month))
        return int(existing["budget_id"])
    return execute("INSERT INTO budgets(month, amount) VALUES(?, ?)", (month, amount_value))


def list_budgets() -> list[dict]:
    return fetch_all(
        """
        SELECT
            b.budget_id,
            b.month,
            b.amount AS budget,
            COALESCE(SUM(CASE WHEN t.type = 'Expense' THEN t.amount ELSE 0 END), 0) AS spent,
            b.amount - COALESCE(SUM(CASE WHEN t.type = 'Expense' THEN t.amount ELSE 0 END), 0) AS remaining
        FROM budgets b
        LEFT JOIN transactions t ON strftime('%Y-%m', t.date) = b.month
        GROUP BY b.budget_id, b.month, b.amount
        ORDER BY b.month DESC
        """
    )
