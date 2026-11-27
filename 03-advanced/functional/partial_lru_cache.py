"""
Topic: partial_lru_cache | Concept: functional | Stage: 03-advanced
Run:   python3 03-advanced/functional/partial_lru_cache.py

Explore:
* functools.partial fixes some arguments of a function
* lru_cache / cache memoize results (arguments must be hashable)
* cache_info() and cache_clear()
* cached_property computes once per instance
* map, filter and sorted(key=...) with small functions
"""

import time
from functools import cache, cached_property, lru_cache, partial


def power(base: float, exponent: float) -> float:
    return base**exponent


@cache
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


@lru_cache(maxsize=2)
def slow_square(n: int) -> int:
    time.sleep(0.02)
    return n * n


class Report:
    def __init__(self, rows: list[int]) -> None:
        self.rows = rows

    @cached_property
    def total(self) -> int:
        print("  (computing total once)")
        return sum(self.rows)


def main() -> None:
    print("Topic: partial and caching")

    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)
    print(f"square(5) = {square(5)}, cube(2) = {cube(2)}, square.keywords = {square.keywords}")
    print(f"int base 2 parser: {partial(int, base=2)('1011')}")

    print(f"fib(80) = {fib(80)}, {fib.cache_info()}")

    for n in [2, 3, 2, 4, 2]:
        slow_square(n)
    print(f"lru_cache(maxsize=2): {slow_square.cache_info()}")

    report = Report([1, 2, 3])
    print(f"total = {report.total}, again = {report.total}")

    words = ["kiwi", "Banana", "apple"]
    print(f"map/filter = {list(map(str.upper, filter(lambda w: len(w) > 4, words)))}")
    print(f"sorted case-insensitive = {sorted(words, key=str.lower)}")


if __name__ == "__main__":
    main()
