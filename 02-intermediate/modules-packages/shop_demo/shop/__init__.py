"""The shop package.

__init__.py runs on `import shop`. It re-exports the public names so callers
can write `from shop import Item` instead of `from shop.inventory import Item`.
"""

from .inventory import Inventory, Item
from .pricing import apply_discount, total_price

__all__ = ["Inventory", "Item", "apply_discount", "total_price"]  # what `from shop import *` gives

VERSION = "1.0"
