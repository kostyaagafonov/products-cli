"""Конвейер последовательной обработки товаров."""

from ..factories.transformers import ProductOperation


class CheckoutPipeline:
    """Конвейер для последовательного оформления заказа."""

    def __init__(self, operations: list[ProductOperation]) -> None:
        """Сохраняет список операций обработки."""
        self._operations = list(operations)

    def process(self, items: list[dict]) -> list[dict]:
        """Последовательно применяет операции к товарам."""
        current = items

        for operation in self._operations:
            current = operation(current)

        return current

    def __len__(self) -> int:
        """Возвращает количество операций в конвейере."""
        return len(self._operations)

    def __iter__(self):
        """Возвращает итератор по операциям конвейера."""
        return iter(self._operations)
