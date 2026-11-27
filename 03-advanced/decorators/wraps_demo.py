"""
Topic: wraps_demo | Concept: decorators | Stage: 03-advanced
Run:   python3 03-advanced/decorators/wraps_demo.py

Explore:
* Without functools.wraps, the wrapper hides the name, docstring and signature
* @functools.wraps(func) copies them across and sets __wrapped__
* __wrapped__ gives back the original, undecorated function
* inspect.signature follows __wrapped__
"""

import functools
import inspect


def plain(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


def wrapped(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@plain
def area_plain(width: float, height: float = 1.0) -> float:
    """Area of a rectangle."""
    return width * height


@wrapped
def area_wrapped(width: float, height: float = 1.0) -> float:
    """Area of a rectangle."""
    return width * height


def main() -> None:
    print("Topic: functools.wraps")

    for fn in (area_plain, area_wrapped):
        print(f"name = {fn.__name__!r:16} doc = {fn.__doc__!r:28} signature = {inspect.signature(fn)}")

    original = area_wrapped.__wrapped__
    print(f"__wrapped__ is the original: {original.__name__}, result = {original(2, 3)}")
    print(f"plain has __wrapped__: {hasattr(area_plain, '__wrapped__')}")


if __name__ == "__main__":
    main()
