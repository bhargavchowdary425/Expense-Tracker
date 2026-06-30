"""Category operations."""

from __future__ import annotations

from database import execute, fetch_all, fetch_one
from utils import require_text


def add_category(name: str, category_type: str) -> int:
    return execute(
        "INSERT INTO categories(name, type) VALUES(?, ?)",
        (require_text(name, "Category name"), require_text(category_type, "Category type")),
    )


def list_categories(category_type: str = "") -> list[dict]:
    if category_type:
        return fetch_all("SELECT * FROM categories WHERE type = ? ORDER BY name", (category_type,))
    return fetch_all("SELECT * FROM categories ORDER BY type, name")


def get_category_by_name(name: str) -> dict | None:
    return fetch_one("SELECT * FROM categories WHERE name = ?", (name,))
