"""Тесты модуля calculator."""

import pytest

from calculator import add, divide, multiply, subtract


class TestAdd:
    def test_positive(self) -> None:
        assert add(2, 3) == 5

    def test_negative(self) -> None:
        assert add(-4, 1) == -3

    def test_float(self) -> None:
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_type_error(self) -> None:
        with pytest.raises(TypeError):
            add("2", 3)  # type: ignore[arg-type]

    def test_bool_rejected(self) -> None:
        with pytest.raises(TypeError):
            add(True, 1)  # type: ignore[arg-type]


class TestSubtract:
    def test_basic(self) -> None:
        assert subtract(10, 4) == 6


class TestMultiply:
    def test_basic(self) -> None:
        assert multiply(3, 4) == 12

    def test_zero(self) -> None:
        assert multiply(7, 0) == 0


class TestDivide:
    def test_basic(self) -> None:
        assert divide(10, 2) == 5.0

    def test_float_result(self) -> None:
        assert divide(1, 4) == 0.25

    def test_zero_division(self) -> None:
        with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
            divide(1, 0)

    def test_type_error(self) -> None:
        with pytest.raises(TypeError):
            divide(1, "2")  # type: ignore[arg-type]
