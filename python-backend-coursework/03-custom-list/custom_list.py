"""
Модуль содержит класс CustomList, расширяющий встроенный list.

CustomList поддерживает поэлементное сложение и вычитание с другими списками, CustomList и числами.
Также переопределены операторы сравнения — сравнение идет по сумме элементов.
"""

from itertools import zip_longest
from typing import Union, Iterable


class CustomList(list):
    """Пользовательский список с поддержкой арифметики и сравнения по сумме."""

    def __add__(self, other: Union[int, float, Iterable]) -> "CustomList":
        """
        Складывает элементы текущего списка с другим списком или числом.

        Если other — итерируемый объект, происходит поэлементное сложение.
        Если other — число, оно прибавляется к каждому элементу.
        """
        if isinstance(other, Iterable) and not isinstance(other, (str, bytes)):
            result = [a + b for a, b in zip_longest(self, other, fillvalue=0)]
            return CustomList(result)
        if isinstance(other, (int, float)):
            return CustomList([x + other for x in self])
        return NotImplemented

    def __radd__(self, other: Union[int, float, Iterable]) -> "CustomList":
        """
        Поддержка обратного сложения: int + CustomList или list + CustomList.
        """
        return self.__add__(other)

    def __sub__(self, other: Union[int, float, Iterable]) -> "CustomList":
        """
        Вычитает из текущего списка другой список или число.

        Если other — итерируемый объект, происходит поэлементное вычитание.
        Если other — число, оно вычитается из каждого элемента.
        """
        if isinstance(other, Iterable) and not isinstance(other, (str, bytes)):
            result = [a - b for a, b in zip_longest(self, other, fillvalue=0)]
            return CustomList(result)
        if isinstance(other, (int, float)):
            return CustomList([x - other for x in self])
        return NotImplemented

    def __rsub__(self, other: Union[int, float, Iterable]) -> "CustomList":
        """
        Обратное вычитание: список или число минус CustomList.
        """
        if isinstance(other, Iterable) and not isinstance(other, (str, bytes)):
            result = [a - b for a, b in zip_longest(other, self, fillvalue=0)]
            return CustomList(result)
        if isinstance(other, (int, float)):
            return CustomList([other - x for x in self])
        return NotImplemented

    def __eq__(self, other) -> bool:
        """
        Проверяет равенство поэлементно с другим CustomList.
        """
        if isinstance(other, CustomList):
            return sum(self) == sum(other)
        return NotImplemented

    def __lt__(self, other) -> bool:
        """
        Сравнение по сумме элементов: self < other.
        """
        if isinstance(other, CustomList):
            return sum(self) < sum(other)
        return NotImplemented

    def __le__(self, other) -> bool:
        """
        Сравнение по сумме элементов: self <= other.
        """
        if isinstance(other, CustomList):
            return sum(self) <= sum(other)
        return NotImplemented

    def __gt__(self, other) -> bool:
        """
        Сравнение по сумме элементов: self > other.
        """
        if isinstance(other, CustomList):
            return sum(self) > sum(other)
        return NotImplemented

    def __ge__(self, other) -> bool:
        """
        Сравнение по сумме элементов: self >= other.
        """
        if isinstance(other, CustomList):
            return sum(self) >= sum(other)
        return NotImplemented

    def __str__(self) -> str:
        """
        Возвращает строку с элементами списка и их суммой.
        """
        return f"{super().__str__()} (sum: {sum(self)})"
