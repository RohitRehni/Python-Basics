"""Stock keeping. Has no imports from the rest of the package."""

from dataclasses import dataclass


@dataclass
class Item:
    name: str
    price: float
    quantity: int = 0


class Inventory:
    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def add(self, item: Item) -> None:
        self._items[item.name] = item

    def get(self, name: str) -> Item:
        return self._items[name]

    def in_stock(self) -> list[Item]:
        return [item for item in self._items.values() if item.quantity > 0]
