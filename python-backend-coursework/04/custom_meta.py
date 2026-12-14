"""Модуль с метаклассом CustomMeta, переименовывающим атрибуты класса.

Все атрибуты и методы (кроме магических) получают префикс custom_.
Запрещён доступ к оригинальным именам.
"""


class CustomMeta(type):
    """Метакласс, добавляющий префикс 'custom_' к атрибутам и управляющий доступом."""

    def __new__(mcs, name, bases, dct):
        new_attrs = {}
        for key, value in dct.items():
            if key.startswith("__") and key.endswith("__"):
                new_attrs[key] = value
            else:
                new_attrs[f"custom_{key}"] = value
        cls = super().__new__(mcs, name, bases, new_attrs)
        return cls

    def __setattr__(cls, key, value):
        """Переименовывает атрибут при установке на уровне класса."""
        if key.startswith("__") and key.endswith("__"):
            super().__setattr__(key, value)
        elif key.startswith("custom_"):
            super().__setattr__(key, value)
        else:
            super().__setattr__(f"custom_{key}", value)

    def __call__(cls, *args, **kwargs):
        """Создаёт подкласс-обёртку, в котором уже переопределены __setattr__ и __getattribute__."""

        class Wrapped(cls):
            def __setattr__(cls, key, value):
                if key.startswith("__") and key.endswith("__"):
                    super().__setattr__(key, value)
                elif key.startswith("custom_"):
                    super().__setattr__(key, value)
                else:
                    super().__setattr__(f"custom_{key}", value)

            def __getattribute__(cls, item):
                if item.startswith("__") and item.endswith("__"):
                    return super().__getattribute__(item)
                if item.startswith("custom_"):
                    return super().__getattribute__(item)
                raise AttributeError(f"No such attribute: {item}")

        return super(CustomMeta, Wrapped).__call__(*args, **kwargs)


class CustomClass(metaclass=CustomMeta):
    """Класс с атрибутами, переименованными через метакласс."""

    x = 50

    def __init__(self, val=99):
        self.val = val

    def line(self):
        return 100

    def __str__(self):
        return "Custom_by_metaclass"
