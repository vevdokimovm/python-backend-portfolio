"""
Тесты для генератора filter_lines с разными граничными случаями.
"""

import io
from file_filter import filter_lines


def test_line_with_multiple_matches() -> None:
    """Строка содержит сразу несколько искомых слов."""
    file = io.StringIO("кошка собака кот\n")
    result = list(filter_lines(file, ["кошка", "кот"], []))
    assert result == ["кошка собака кот"]


def test_line_equals_search_word() -> None:
    """Строка совпадает с искомым словом."""
    file = io.StringIO("кот\nпёс\n")
    result = list(filter_lines(file, ["кот"], []))
    assert result == ["кот"]


def test_line_equals_stop_word() -> None:
    """Строка совпадает со стоп-словом — исключается."""
    file = io.StringIO("кот\n")
    result = list(filter_lines(file, ["кот"], ["кот"]))
    assert not result


def test_single_char_search_stop() -> None:
    """Одиночные символы в фильтре и стопах."""
    file = io.StringIO("а б в г\n")
    result = list(filter_lines(file, ["а", "в"], ["б"]))
    assert not result


def test_empty_lines_and_spaces() -> None:
    """Пустые строки и пробелы пропускаются корректно."""
    file = io.StringIO("\n\n   \nкот\n")
    result = list(filter_lines(file, ["кот"], []))
    assert result == ["кот"]
