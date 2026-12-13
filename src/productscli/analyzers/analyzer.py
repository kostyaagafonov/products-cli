"""Класс корзины товаров с возможностью применять операции."""

from ..factories.transformers import ProductOperation


class ShoppingCart:
    """Корзина товаров с историей выполненных операций."""

    def __init__(self, items: list[dict]) -> None:
        """Инициализирует корзину и историю операций."""
        self._items = items
        self._history: list[str] = []

    def __call__(self, operation: ProductOperation) -> list[dict]:
        """Применяет операцию и записывает её название."""
        result = operation(self._items)

        self._items[:] = result
        self._history.append(operation.__name__)

        return self._items

    def __len__(self) -> int:
        """Возвращает количество товаров в корзине."""
        return len(self._items)

    def __str__(self) -> str:
        """Возвращает текстовое представление первых трёх товаров."""
        return str(self._items[:3])

    def history(self) -> list[str]:
        """Возвращает копию истории операций."""
        return self._history.copy()
