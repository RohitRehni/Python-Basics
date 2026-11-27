"""
Topic: comparison_op | Concept: operators | Stage: 01-basics
Run:   python3 01-basics/operators/comparison_op.py

Explore:
* == compares values; `is` compares identity
* Chained comparisons: 0 < x < 100
* True == 1 is True (bool is an int)
* Truthiness: 0, "", [], {}, None are falsy
* `and` / `or` return one of their operands, not just True/False
* 1 == "1" is False, but 1 < "1" raises TypeError
"""


def main() -> None:
    print("Topic: comparison operators")

    a, b = [1, 2], [1, 2]
    print(f"a == b: {a == b}, a is b: {a is b}")

    x = 42
    print(f"0 < {x} < 100: {0 < x < 100}")
    print(f"True == 1: {True == 1}")

    for value in [0, "", [], None, "text", 3]:
        print(f"bool({value!r}) = {bool(value)}")

    name = "" or "default"
    print(f'"" or "default" -> {name!r}')

    try:
        print(1 < "1")
    except TypeError as err:
        print(f"1 < '1' -> TypeError: {err}")


if __name__ == "__main__":
    main()
