"""
Модуль с декоратором повторного запуска функции при возникновении исключения.
"""

from functools import wraps
from typing import Callable


def retry_deco(
    retries: int = 3, expected_exceptions: list[type[BaseException]] | None = None
) -> Callable:
    """
    Декоратор, повторяющий вызов функции при исключении.

    :param retries: Количество повторных попыток
    :param expected_exceptions: Исключения, при которых НЕ нужно делать повтор
    :return: Обёрнутая функция
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f'run "{func.__name__}" with', end=" ")
            if args:
                print(f"positional args = {args}", end="")
                if kwargs:
                    print(f", keyword kwargs = {kwargs}")
                else:
                    print()
            elif kwargs:
                print(f"keyword kwargs = {kwargs}")
            else:
                print("no arguments")

            last_exception = None

            for attempt in range(1, retries + 1):
                try:
                    result = func(*args, **kwargs)
                    print(f"attempt = {attempt}, result = {result}")
                    return result
                except Exception as exc:
                    if expected_exceptions and isinstance(
                        exc, tuple(expected_exceptions)
                    ):
                        print(
                            f"attempt = {attempt}, exception = {type(exc).__name__} # нет перезапуска"  # noqa: E501  # pylint: disable=line-too-long
                        )
                        raise
                    print(f"attempt = {attempt}, exception = {type(exc).__name__}")
                    last_exception = exc

            raise last_exception

        return wrapper

    return decorator
