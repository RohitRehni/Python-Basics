"""Price rules. Shows both import styles inside a package."""

from shop.inventory import Item  # absolute import: full path from the package root
from . import inventory  # relative import: `.` is this package

TAX_RATE = 0.18


def apply_discount(item: Item, percent: float) -> float:
    return round(item.price * (1 - percent / 100), 2)


def total_price(items: list[inventory.Item]) -> float:
    subtotal = sum(item.price * item.quantity for item in items)
    return round(subtotal * (1 + TAX_RATE), 2)
