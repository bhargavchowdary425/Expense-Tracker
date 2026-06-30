"""Income and expense CRUD operations."""

from __future__ import annotations

from database import execute, fetch_all
from utils import require_amount, require_date, require_text


def add_transaction(date: str, transaction_type: str, category_id: int, amount: str, note: str = "") -> int:
    return execute(
        """
        INSERT INTO transactions(date, type, category_id, amount, note)
        VALUES(?, ?, ?, ?, ?)
        """,
        (
            require_date(date),
            require_text(transaction_type, "Type"),
            int(category_id),
            require_amount(amount),
            note.strip(),
        ),
    )


def update_transaction(transaction_id: int, date: str, transaction_type: str, category_id: int, amount: str, note: str = "") -> None:
    execute(
        """
        UPDATE transactions
        SET date = ?, type = ?, category_id = ?, amount = ?, note = ?
        WHERE transaction_id = ?
        """,
        (
            require_date(date),
            require_text(transaction_type, "Type"),
            int(category_id),
            require_amount(amount),
            note.strip(),
            int(transaction_id),
        ),
    )


def delete_transaction(transaction_id: int) -> None:
    execute("DELETE FROM transactions WHERE transaction_id = ?", (int(transaction_id),))


def list_transactions(search: str = "", month: str = "") -> list[dict]:
    where = []
    params: list[str] = []
    if search.strip():
        where.append("(c.name LIKE ? OR t.note LIKE ? OR t.type LIKE ?)")
        pattern = f"%{search.strip()}%"
        params.extend([pattern, pattern, pattern])
    if month.strip():
        where.append("strftime('%Y-%m', t.date) = ?")
        params.append(month.strip())
    clause = "WHERE " + " AND ".join(where) if where else ""
    return fetch_all(
        f"""
        SELECT
            t.transaction_id,
            t.date,
            t.type,
            c.name AS category,
            t.amount,
            COALESCE(t.note, '') AS note
        FROM transactions t
        JOIN categories c ON c.category_id = t.category_id
        {clause}
        ORDER BY t.date DESC, t.transaction_id DESC
        """,
        params,
    )
