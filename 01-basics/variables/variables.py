"""
Topic: variables | Concept: variables | Stage: 01-basics
Run:   python3 01-basics/variables/variables.py

Explore:
* Names are labels bound to objects: no declarations, no fixed types
* Rebinding a name to a value of a different type
* Multiple assignment and swapping: a, b = b, a
* Constants are only a convention: UPPER_CASE
* Type hints are not checked at runtime
* `is` and id(): two names can point at the same object
"""

MAX_POINTS = 100_000


def main() -> None:
    print("Topic: variables")

    x = 5
    x = "now a string"  # allowed: the name is simply rebound
    print(f"x = {x!r}, MAX_POINTS = {MAX_POINTS}")

    a, b = 1, 2
    a, b = b, a
    print(f"after swap: a = {a}, b = {b}")

    count: int = "not an int"  # type hints are not enforced
    print(f"count = {count!r}")

    list1 = [1, 2]
    list2 = list1  # the same object, not a copy
    list2.append(3)
    print(f"list1 = {list1}, same object: {list1 is list2}")

    # TODO: add your own experiments here


if __name__ == "__main__":
    main()
