"""Тесты для метакласса CustomMeta.

Проверяют:
- создание атрибутов с префиксом custom_
- отсутствие оригинальных имён
- доступ к динамически добавленным атрибутам
"""

import pytest
from custom_meta import CustomClass


def test_custom_attrs_present():
    """Проверяет наличие всех custom_ атрибутов и методов."""
    inst = CustomClass()

    # Проверяем атрибуты у класса
    assert hasattr(CustomClass, "custom_x")
    assert CustomClass.custom_x == 50  # pylint: disable=no-member
    with pytest.raises(AttributeError):
        _ = CustomClass.x

    # Проверяем атрибуты у экземпляра
    assert hasattr(inst, "custom_x")
    assert inst.custom_x == 50

    assert hasattr(inst, "custom_val")
    assert inst.custom_val == 99

    assert hasattr(inst, "custom_line")
    assert inst.custom_line() == 100

    assert str(inst) == "Custom_by_metaclass"

    inst.dynamic = "added later"
    assert inst.custom_dynamic == "added later"


def test_original_attrs_absent():
    """Проверяет, что оригинальные имена атрибутов не доступны."""
    inst = CustomClass()

    for attr in ("x", "val", "line", "dynamic"):
        with pytest.raises(AttributeError):
            _ = getattr(inst, attr)

    with pytest.raises(AttributeError):
        _ = getattr(CustomClass, "x")
