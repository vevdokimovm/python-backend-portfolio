"""Тесты для декоратора retry_deco — проверка повторов, логов, исключений."""

import pytest
from retry_decorator import retry_deco


@retry_deco(3)
def add(a, b):
    return a + b


@retry_deco(3)
def sometimes_fails(counter: dict):
    counter["calls"] += 1
    if counter["calls"] < 3:
        raise ValueError("fail")
    return "done"


@retry_deco(3)
def check_str(value=None):
    if value is None:
        raise ValueError()
    return isinstance(value, str)


@retry_deco(2, [ValueError])
def check_int(value=None):
    if value is None:
        raise ValueError()
    return isinstance(value, int)


def test_add_success(capsys):
    """Тест: успешный вызов функции без исключений."""
    result = add(2, 3)
    assert result == 5
    out = capsys.readouterr().out
    assert 'run "add"' in out
    assert "attempt = 1, result = 5" in out


def test_check_str_success(capsys):
    """Тест: функция возвращает True без ошибок."""
    result = check_str(value="abc")
    assert result is True
    out = capsys.readouterr().out
    assert 'run "check_str"' in out
    assert "attempt = 1, result = True" in out


def test_check_str_failure(capsys):
    """Тест: 3 попытки при ValueError (не входит в expected_exceptions)."""
    with pytest.raises(ValueError):
        check_str(value=None)
    out = capsys.readouterr().out
    assert 'run "check_str"' in out
    assert out.count("attempt =") == 3
    assert "exception = ValueError" in out


def test_check_int_expected_exception_no_retry(capsys):
    """Тест: ValueError в списке expected_exceptions → без повторов."""
    with pytest.raises(ValueError):
        check_int(value=None)
    out = capsys.readouterr().out
    assert 'run "check_int"' in out
    assert out.count("attempt =") == 1
    assert "exception = ValueError" in out
    assert "# нет перезапуска" in out


def test_check_int_success(capsys):
    """Тест: успешный вызов с expected_exceptions (без ошибок)."""
    assert check_int(123) is True
    out = capsys.readouterr().out
    assert "attempt = 1, result = True" in out


def test_retry_then_success(capsys):
    """Тест: 2 неудачные попытки → успешная 3-я."""
    counter = {"calls": 0}
    result = sometimes_fails(counter)
    assert result == "done"
    out = capsys.readouterr().out
    assert out.count("exception = ValueError") == 2
    assert "attempt = 3, result = done" in out
