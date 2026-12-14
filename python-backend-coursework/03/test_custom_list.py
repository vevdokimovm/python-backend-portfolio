"""Модуль с тестами для класса CustomList.

Покрывает арифметику, сравнение по сумме и проверку неизменности списков.
Сравнение в арифметических операциях — поэлементное (через list()).
Сравнение между CustomList — по сумме.
"""

from custom_list import CustomList


def test_add_lists_equal_length():
    """Проверяет сложение CustomList одинаковой длины."""
    a = CustomList([1, 2, 3])
    b = CustomList([4, 5, 6])
    result = a + b
    assert list(result) == [5, 7, 9]
    assert list(a) == [1, 2, 3]
    assert list(b) == [4, 5, 6]


def test_add_lists_different_length():
    """Проверяет сложение CustomList разной длины."""
    a = CustomList([1, 2])
    b = CustomList([4, 5, 6])
    result = a + b
    assert list(result) == [5, 7, 6]
    assert list(a) == [1, 2]
    assert list(b) == [4, 5, 6]


def test_add_with_int():
    """Проверяет сложение CustomList с числом."""
    a = CustomList([1, 2, 3])
    result = a + 10
    assert list(result) == [11, 12, 13]
    assert list(a) == [1, 2, 3]


def test_radd_with_int():
    """Проверяет обратное сложение: int + CustomList."""
    a = CustomList([1, 2, 3])
    result = 10 + a
    assert list(result) == [11, 12, 13]
    assert list(a) == [1, 2, 3]


def test_sub_lists_equal_length():
    """Проверяет вычитание CustomList одинаковой длины."""
    a = CustomList([5, 7, 9])
    b = CustomList([1, 2, 3])
    result = a - b
    assert list(result) == [4, 5, 6]
    assert list(a) == [5, 7, 9]
    assert list(b) == [1, 2, 3]


def test_sub_lists_different_length():
    """Проверяет вычитание CustomList разной длины."""
    a = CustomList([5, 7])
    b = CustomList([1, 2, 3])
    result = a - b
    assert list(result) == [4, 5, -3]
    assert list(a) == [5, 7]
    assert list(b) == [1, 2, 3]


def test_sub_with_int():
    """Проверяет вычитание числа из CustomList."""
    a = CustomList([10, 20])
    result = a - 5
    assert list(result) == [5, 15]
    assert list(a) == [10, 20]


def test_rsub_with_int():
    """Проверяет обратное вычитание: int - CustomList."""
    a = CustomList([2, 5])
    result = 10 - a
    assert list(result) == [8, 5]
    assert list(a) == [2, 5]


def test_sub_list_right():
    """Проверяет вычитание list из CustomList."""
    a = CustomList([10])
    b = [2, 5]
    result = a - b
    assert list(result) == [8, -5]
    assert list(a) == [10]
    assert b == [2, 5]


def test_rsub_list_left():
    """Проверяет вычитание CustomList из list."""
    a = [2, 5]
    b = CustomList([10])
    result = a - b
    assert list(result) == [-8, 5]
    assert list(b) == [10]
    assert a == [2, 5]


def test_add_list_right():
    """Проверяет сложение CustomList с list."""
    a = CustomList([10])
    b = [2, 5]
    result = a + b
    assert list(result) == [12, 5]
    assert list(a) == [10]
    assert b == [2, 5]


def test_radd_list_left():
    """Проверяет сложение list с CustomList."""
    a = [2, 5]
    b = CustomList([10])
    result = a + b
    assert list(result) == [12, 5]
    assert list(b) == [10]
    assert a == [2, 5]


def test_comparisons():
    """Проверяет сравнение по сумме элементов между CustomList."""
    a = CustomList([1, 2, 3])
    b = CustomList([3, 3])
    c = CustomList([10])
    d = CustomList([5, 4, 1])
    assert a == b  # 6 == 6
    assert a < c  # 6 < 10
    assert c > b  # 10 > 6
    assert d >= b  # 10 >= 6
    assert a <= d  # 6 <= 10
