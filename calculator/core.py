"""Арифметические операции с валидацией входных данных."""

from __future__ import annotations

from numbers import Real


def _check_numbers(*values: Real) -> None:
    """Проверить, что все аргументы — числа (bool не считается числом)."""
    for value in values:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(f"Ожидалось число, получено {type(value).__name__}")


def add(a: Real, b: Real) -> Real:
    """Вернуть сумму a + b."""
    _check_numbers(a, b)
    return a + b


def subtract(a: Real, b: Real) -> Real:
    """Вернуть разность a - b."""
    _check_numbers(a, b)
    return a - b


def multiply(a: Real, b: Real) -> Real:
    """Вернуть произведение a * b."""
    _check_numbers(a, b)
    return a * b


def divide(a: Real, b: Real) -> float:
    """Вернуть частное a / b.

    Raises:
        ZeroDivisionError: если b == 0.
        TypeError: если аргумент не число.
    """
    _check_numbers(a, b)
    if b == 0:
        raise ZeroDivisionError("Деление на ноль запрещено")
    return a / b
