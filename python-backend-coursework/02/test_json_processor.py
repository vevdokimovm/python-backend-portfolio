"""Тесты для декоратора json_processor."""


from json_processor import process_json


def test_basic_matching(capsys):
    """Простое совпадение токенов и ключей (регистр важен для ключей)."""
    json_str = '{"Key1": "Hello world", "Key2": "Bye"}'
    required_keys = ["Key1"]
    tokens = ["hello"]

    process_json(
        json_str, required_keys, tokens, lambda key, token: print(f"{key}-{token}")
    )

    captured = capsys.readouterr().out.strip().splitlines()
    assert "Key1-hello" in captured


def test_token_case_insensitive(capsys):
    """Поиск токенов должен быть регистронезависимым."""
    json_str = '{"Important": "SOMETHING cool"}'
    required_keys = ["Important"]
    tokens = ["cool"]

    process_json(
        json_str, required_keys, tokens, lambda key, token: print(f"{key}-{token}")
    )

    out = capsys.readouterr().out.strip()
    assert out == "Important-cool"


def test_callback_not_called_if_token_absent(capsys):
    """Callback не вызывается, если токен не найден."""
    json_str = '{"key": "this is text"}'
    required_keys = ["key"]
    tokens = ["absent"]

    process_json(json_str, required_keys, tokens, lambda key, token: print("MATCHED"))

    out = capsys.readouterr().out.strip()
    assert out == ""


def test_no_required_keys(capsys):
    """Если список ключей не указан — ищем во всех строках."""
    json_str = '{"a": "aaa BBB", "b": "ccc"}'
    tokens = ["bbb"]

    process_json(json_str, None, tokens, lambda k, t: print(f"{k}-{t}"))
    out = capsys.readouterr().out.strip()
    assert out == "a-bbb"


def test_non_str_values_ignored(capsys):
    """Нестрочные значения пропускаются."""
    json_str = '{"a": 123, "b": ["test"], "c": null, "d": "hello"}'
    tokens = ["hello"]
    required_keys = ["a", "b", "c", "d"]

    process_json(json_str, required_keys, tokens, lambda k, t: print(f"{k}-{t}"))
    out = capsys.readouterr().out.strip()
    assert out == "d-hello"
