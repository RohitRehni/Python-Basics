"""
Topic: reduce_demo | Concept: functional | Stage: 03-advanced
Run:   python3 03-advanced/functional/reduce_demo.py

Explore:
* functools.reduce folds a list into one value, left to right
* The initial value matters for empty lists
* operator module: add, mul, itemgetter, attrgetter instead of lambdas
* Function composition built with reduce
* Often sum(), max(), math.prod() or a loop is clearer than reduce
"""

import math
import operator
from functools import reduce


def compose(*funcs):
    return reduce(lambda f, g: lambda x: g(f(x)), funcs)


def main() -> None:
    print("Topic: reduce")

    nums = [1, 2, 3, 4, 5]
    print(f"reduce(add) = {reduce(operator.add, nums)}, sum = {sum(nums)}")
    print(f"reduce(mul) = {reduce(operator.mul, nums)}, math.prod = {math.prod(nums)}")
    print(f"empty list with initial 0 = {reduce(operator.add, [], 0)}")

    steps = reduce(lambda acc, n: acc + [acc[-1] + n], nums, [0])
    print(f"running totals via reduce = {steps}")

    words = ["go", "rust", "python"]
    print(f"longest = {reduce(lambda a, b: a if len(a) >= len(b) else b, words)}")

    nested = {"a": {"b": {"c": 42}}}
    print(f"deep get = {reduce(operator.getitem, ['a', 'b', 'c'], nested)}")

    rows = [("ann", 31), ("bob", 25)]
    print(f"sorted by age with itemgetter = {sorted(rows, key=operator.itemgetter(1))}")

    clean = compose(str.strip, str.lower, lambda s: s.replace(" ", "-"))
    print(f"compose(strip, lower, slug)('  Hello World ') = {clean('  Hello World ')!r}")


if __name__ == "__main__":
    main()
