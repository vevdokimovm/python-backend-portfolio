"""Модуль тестов для дескрипторов Integer, String и PositiveInteger.

Проверяется:
- валидность значений
- выброс исключений при невалидных данных
- независимость экземпляров
- сохранение старого значения при ошибке
- возможность валидного изменения значений
"""

import pytest
from descriptors import Data


def test_valid_values():
    """Проверка корректного присваивания валидных значений."""
    d = Data(num=1, name="Item", price=100)
    assert d.num == 1
    assert d.name == "Item"
    assert d.price == 100


def test_invalid_integer():
    """Ошибка при передаче строки в Integer."""
    d = Data(1, "Test", 5)
    with pytest.raises(TypeError, match="Поле _num"):
        d.num = "wrong"


def test_invalid_string():
    """Ошибка при передаче не-строки в String."""
    d = Data(1, "Test", 5)
    with pytest.raises(TypeError, match="Поле _name"):
        d.name = 123


def test_invalid_positive_integer_type():
    """Ошибка при передаче строки в PositiveInteger."""
    d = Data(1, "Test", 5)
    with pytest.raises(TypeError, match="Поле _price"):
        d.price = "free"


def test_invalid_positive_integer_value():
    """Ошибка при передаче отрицательного значения в PositiveInteger."""
    d = Data(1, "Test", 5)
    with pytest.raises(ValueError, match="Поле _price"):
        d.price = -10


def test_value_not_changed_on_error():
    """Убедиться, что при ошибке старое значение сохраняется для всех дескрипторов."""
    d = Data(10, "Good", 99)

    # Integer
    try:
        d.num = "bad"
    except TypeError:
        pass
    assert d.num == 10

    # String
    try:
        d.name = 777
    except TypeError:
        pass
    assert d.name == "Good"

    # PositiveInteger
    try:
        d.price = -999
    except ValueError:
        pass
    assert d.price == 99


def test_valid_changes():
    """Проверка корректного изменения значений всех типов."""
    d = Data(1, "Test", 10)

    d.num = -42  # Integer
    d.name = "Updated"  # String
    d.price = 500  # PositiveInteger

    assert d.num == -42
    assert d.name == "Updated"
    assert d.price == 500


def test_independence_between_instances():
    """Проверка, что данные разных экземпляров независимы."""
    d1 = Data(1, "A", 100)
    d2 = Data(2, "B", 200)

    d1.num = 111
    d2.num = 222

    assert d1.num == 111
    assert d2.num == 222

    d1.name = "Alpha"
    d2.name = "Beta"
    assert d1.name == "Alpha"
    assert d2.name == "Beta"
