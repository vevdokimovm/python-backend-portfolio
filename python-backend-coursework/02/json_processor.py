"""
Модуль для обработки JSON-строки с фильтрацией по ключам и токенам.
"""

import json
from typing import Callable


def process_json(
    json_str: str,
    required_keys: list[str] | None = None,
    tokens: list[str] | None = None,
    callback: Callable[[str, str], None] | None = None,
) -> None:
    """
    Обработка JSON-строки: фильтрация ключей и поиск токенов.

    :param json_str: строка с JSON
    :param required_keys: список ключей, которые надо обработать (регистрозависимо)
    :param tokens: список токенов, которые надо искать (регистронезависимо)
    :param callback: функция для вызова при совпадении токена
    """
    data = json.loads(json_str)
    if not isinstance(data, dict):
        raise ValueError("Ожидается словарь")

    for key, value in data.items():
        if required_keys and key not in required_keys:
            continue
        if not isinstance(value, str):
            continue

        for token in tokens or []:
            if token.lower() in value.lower():
                if callback:
                    callback(key, token)
