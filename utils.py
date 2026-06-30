"""Validation and formatting helpers."""

from __future__ import annotations

from datetime import datetime
from typing import Any


class ValidationError(ValueError):
    """Raised when user input is invalid."""


def require_text(value: str, field_name: str) -> str:
    cleaned = str(value).strip()
    if not cleaned:
        raise ValidationError(f"{field_name} is required.")
    return cleaned


def require_date(value: str) -> str:
    date_text = require_text(value, "Date")
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError as exc:
        raise ValidationError("Date must use YYYY-MM-DD format.") from exc
    return date_text


def require_month(value: str) -> str:
    month_text = require_text(value, "Month")
    try:
        datetime.strptime(month_text, "%Y-%m")
    except ValueError as exc:
        raise ValidationError("Month must use YYYY-MM format.") from exc
    return month_text


def require_amount(value: Any, field_name: str = "Amount") -> float:
    try:
        amount = float(value)
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"{field_name} must be a valid number.") from exc
    if amount <= 0:
        raise ValidationError(f"{field_name} must be greater than zero.")
    return round(amount, 2)


def format_money(value: float | int | None) -> str:
    value = 0 if value is None else value
    return f"Rs. {float(value):,.2f}"
