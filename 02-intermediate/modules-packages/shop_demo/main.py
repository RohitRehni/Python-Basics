"""
Topic: shop | Concept: modules-packages | Stage: 02-intermediate
Run:   python3 02-intermediate/modules-packages/shop_demo/main.py

Multi-file lesson: a package is a folder with an __init__.py. Python puts this
file's folder on sys.path, so the shop/ package next to it imports directly.

Files:
* shop/__init__.py:  runs on import, re-exports names, defines __all__
* shop/inventory.py: Item and Inventory
* shop/pricing.py:   uses `from shop.inventory import ...` (absolute) and
                     `from . import inventory` (relative)
* main.py:           the only file you run

Explore:
* import package vs from package import name vs from package.module import name
* What __init__.py re-exports and what __all__ controls
* Absolute vs relative imports (relative ones only work inside a package)
* Running a module inside the package directly fails with
  ModuleNotFoundError, because the package's parent folder is not on sys.path:
  python3 02-intermediate/modules-packages/shop_demo/shop/pricing.py
"""

import shop
from shop import Inventory, Item, total_price
from shop.pricing import TAX_RATE, apply_discount


def main() -> None:
    print("Topic: packages (multi-file)")

    print(f"shop.VERSION = {shop.VERSION}, shop.__all__ = {shop.__all__}")
    print(f"shop loaded from = {'/'.join(shop.__file__.split('/')[-2:])}")

    stock = Inventory()
    stock.add(Item("pen", 1.5, quantity=10))
    stock.add(Item("book", 12.0, quantity=2))
    stock.add(Item("lamp", 30.0))

    available = stock.in_stock()
    print(f"in stock: {[item.name for item in available]}")
    print(f"total with {TAX_RATE:.0%} tax = {total_price(available)}")
    print(f"book with 25% off = {apply_discount(stock.get('book'), 25)}")

    print(f"same class either way: {shop.Item is shop.inventory.Item}")


if __name__ == "__main__":
    main()
