"""Модуль содержит реализацию дескрипторов с валидацией типов и значений.

Содержит:
- Базовый абстрактный класс DescriptorBase с методом validate
- Три дескриптора: Integer, String, PositiveInteger
- Класс Data, использующий эти дескрипторы
"""

from abc import ABC, abstractmethod


class DescriptorBase(ABC):
    """Базовый класс-дескриптор с поддержкой __set_name__, get/set и абстрактной валидацией."""

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"  # pylint: disable=attribute-defined-outside-init

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, None)

    def __set__(self, instance, value):
        self.validate(value)
        setattr(instance, self.private_name, value)

    @abstractmethod
    def validate(self, value):
        """Абстрактный метод валидации значения."""


class Integer(DescriptorBase):
    """Дескриптор, разрешающий только значения типа int."""

    def validate(self, value):
        if not isinstance(value, int):
            raise TypeError(f"Поле {self.private_name} должно быть int")


class String(DescriptorBase):
    """Дескриптор, разрешающий только значения типа str."""

    def validate(self, value):
        if not isinstance(value, str):
            raise TypeError(f"Поле {self.private_name} должно быть str")


class PositiveInteger(DescriptorBase):
    """Дескриптор, разрешающий только положительные int."""

    def validate(self, value):
        if not isinstance(value, int):
            raise TypeError(f"Поле {self.private_name} должно быть int")
        if value <= 0:
            raise ValueError(f"Поле {self.private_name} должно быть положительным")


class Data:
    """Класс, использующий дескрипторы Integer, String и PositiveInteger."""

    num = Integer()
    name = String()
    price = PositiveInteger()

    def __init__(self, num, name, price):
        """Инициализирует экземпляр с проверяемыми значениями."""
        self.num = num
        self.name = name
        self.price = price
