"""
Topic: functions | Concept: functions | Stage: 01-basics
Run:   python3 01-basics/functions/functions.py

Explore:
* Default values and keyword arguments
* *args and **kwargs
* Keyword-only parameters after a bare *
* The mutable default trap: def f(items=[])
* Returning several values (really a tuple)
* lambda for small one-line functions
"""


def add(a, b=10):
    return a + b


def total(*args, **kwargs):
    return sum(args), kwargs


def greet(name, *, loud=False):
    text = f"hello {name}"
    return text.upper() if loud else text


def bad_append(item, items=[]):  # the default list is shared across calls
    items.append(item)
    return items


def good_append(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


def min_max(values):
    return min(values), max(values)


def main() -> None:
    print("Topic: functions")

    print(f"add(2) = {add(2)}, add(2, b=3) = {add(2, b=3)}")
    print(f"total(1, 2, 3, unit='kg') = {total(1, 2, 3, unit='kg')}")
    print(f"greet('ann', loud=True) = {greet('ann', loud=True)}")
    # greet("ann", True)  # TypeError: loud is keyword-only

    bad_append(1)
    print(f"bad_append(2) = {bad_append(2)}")  # [1, 2]: surprise
    good_append(1)
    print(f"good_append(2) = {good_append(2)}")  # [2]

    lo, hi = min_max([4, 9, 1, 7])
    print(f"min = {lo}, max = {hi}")

    square = lambda x: x * x  # noqa: E731
    print(f"square(5) = {square(5)}")


if __name__ == "__main__":
    main()
