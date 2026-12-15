"""Реализация LRUCache без OrderedDict, с использованием двусвязного списка и словаря."""


class Node:
    """Узел двусвязного списка."""

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev: Node | None = None
        self.next: Node | None = None


class LRUCache:
    """Класс LRU-кэша с фиксированной ёмкостью."""

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: dict[object, Node] = {}

        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node):
        """Удаляет узел из списка."""
        prev, nxt = node.prev, node.next
        if prev and nxt:
            prev.next = nxt
            nxt.prev = prev

    def _add_to_front(self, node: Node):
        """Добавляет узел сразу после head (в начало)."""
        node.prev = self.head
        node.next = self.head.next
        if self.head.next:
            self.head.next.prev = node
        self.head.next = node

    def get(self, key: object) -> object | None:
        """Возвращает значение по ключу или None. Перемещает элемент в начало."""
        node = self.cache.get(key)
        if not node:
            return None
        self._remove(node)
        self._add_to_front(node)
        return node.value

    def set(self, key: object, value: object):
        """Устанавливает значение по ключу. Удаляет самый старый, если лимит превышен."""
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self._add_to_front(node)
        self.cache[key] = node

        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            if lru and lru != self.head:
                self._remove(lru)
                del self.cache[lru.key]

    def __getitem__(self, key: object) -> object | None:
        """Позволяет использовать синтаксис cache[key]."""
        return self.get(key)

    def __setitem__(self, key: object, value: object):
        """Позволяет использовать синтаксис cache[key] = value."""
        self.set(key, value)
