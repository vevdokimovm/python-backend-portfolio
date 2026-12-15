"""Тесты для класса LRUCache."""

from lru_cache import LRUCache


def test_set_and_get_basic():
    """Проверка базовых операций set и get."""
    cache = LRUCache(2)
    cache.set("a", 1)
    cache.set("b", 2)

    assert cache.get("a") == 1
    assert cache.get("b") == 2


def test_lru_eviction():
    """Проверка вытеснения наименее используемого элемента."""
    cache = LRUCache(2)
    cache.set("a", 1)
    cache.set("b", 2)
    cache.set("c", 3)

    # "a" должен быть вытеснен
    assert cache.get("a") is None
    assert cache.get("b") == 2
    assert cache.get("c") == 3


def test_update_existing_key():
    """Проверка, что обновление значения сбрасывает позицию LRU."""
    cache = LRUCache(2)
    cache.set("a", 1)
    cache.set("b", 2)
    cache.set("a", 10)  # теперь "b" должен быть LRU
    cache.set("c", 3)

    assert cache.get("b") is None
    assert cache.get("a") == 10
    assert cache.get("c") == 3


def test_get_refreshes_lru():
    """Проверка, что get() обновляет порядок использования."""
    cache = LRUCache(2)
    cache.set("a", 1)
    cache.set("b", 2)
    assert cache.get("a") == 1  # теперь "b" должен быть LRU
    cache.set("c", 3)

    assert cache.get("b") is None
    assert cache.get("a") == 1
    assert cache.get("c") == 3


def test_dict_syntax():
    """Проверка доступа через синтаксис словаря: []"""
    cache = LRUCache(2)
    cache["k1"] = "val1"
    cache["k2"] = "val2"

    assert cache["k1"] == "val1"
    assert cache["k2"] == "val2"
    assert cache["k3"] is None

    _ = cache["k1"]  # читаем — чтобы k2 стал LRU
    cache["k3"] = "val3"

    assert cache["k3"] == "val3"
    assert cache["k2"] is None
    assert cache["k1"] == "val1"


def test_zero_capacity():
    """Кэш с ёмкостью 0 не хранит ничего."""
    cache = LRUCache(0)
    cache["a"] = 1
    assert cache["a"] is None


def test_multiple_evictions():
    """Проверка последовательных вытеснений при вставке более capacity."""
    cache = LRUCache(2)
    cache["a"] = 1
    cache["b"] = 2
    cache["c"] = 3  # вытесняет "a"
    cache["d"] = 4  # вытесняет "b"

    assert cache["a"] is None
    assert cache["b"] is None
    assert cache["c"] == 3
    assert cache["d"] == 4


def test_reinsertion_after_eviction():
    """Проверка, что повторная вставка ключа после его вытеснения работает правильно."""
    cache = LRUCache(2)
    cache["a"] = 1
    cache["b"] = 2
    cache["c"] = 3  # "a" вытеснен
    cache["a"] = 10  # "b" теперь должен быть вытеснен

    assert cache["b"] is None
    assert cache["a"] == 10
    assert cache["c"] == 3
