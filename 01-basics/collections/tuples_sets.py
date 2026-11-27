"""
Topic: tuples_sets | Concept: collections | Stage: 01-basics
Run:   python3 01-basics/collections/tuples_sets.py

Explore:
* Tuples are immutable sequences; a one-element tuple needs a comma: (1,)
* Tuple unpacking, including *rest
* Sets hold unique values in no fixed order; membership tests are fast
* Set operations: | (union), & (intersection), - (difference), ^ (symmetric)
"""


def main() -> None:
    print("Topic: tuples and sets")

    point = (3, 4)
    x, y = point
    print(f"point = {point}, x = {x}, y = {y}, type((1,)) = {type((1,)).__name__}")

    first, *rest = [1, 2, 3, 4]
    print(f"first = {first}, rest = {rest}")

    a = {1, 2, 3}
    b = {2, 3, 4}
    print(f"a | b = {a | b}, a & b = {a & b}, a - b = {a - b}, a ^ b = {a ^ b}")
    print(f"unique letters in 'banana' = {sorted(set('banana'))}")


if __name__ == "__main__":
    main()
