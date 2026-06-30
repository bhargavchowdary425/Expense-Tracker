"""Summary and reporting queries."""

from __future__ import annotations

from database import fetch_all, fetch_one


def dashboard_summary(month: str = "") -> dict:
    params: tuple[str, ...] = ()
    where = ""
    if month:
        where = "WHERE strftime('%Y-%m', date) = ?"
        params = (month,)
    totals = fetch_one(
        f"""
        SELECT
            COALESCE(SUM(CASE WHEN type = 'Income' THEN amount ELSE 0 END), 0) AS income,
            COALESCE(SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END), 0) AS expense
        FROM transactions
        {where}
        """,
        params,
    )
    income = float(totals["income"])
    expense = float(totals["expense"])
    return {"income": income, "expense": expense, "balance": income - expense}


def expense_by_category(month: str = "") -> list[dict]:
    params: tuple[str, ...] = ()
    month_filter = ""
    if month:
        month_filter = "AND strftime('%Y-%m', t.date) = ?"
        params = (month,)
    return fetch_all(
        f"""
        SELECT c.name AS category, SUM(t.amount) AS amount
        FROM transactions t
        JOIN categories c ON c.category_id = t.category_id
        WHERE t.type = 'Expense' {month_filter}
        GROUP BY c.name
        ORDER BY amount DESC
        """,
        params,
    )
