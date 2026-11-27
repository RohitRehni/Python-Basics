"""
Topic: list_dict_set | Concept: comprehensions | Stage: 02-intermediate
Run:   python3 02-intermediate/comprehensions/list_dict_set.py

Explore:
* [expr for x in items if cond] for lists
* {k: v for ...} for dicts, {expr for ...} for sets
* Conditional expression inside: [a if c else b for x in items]
* Generator expressions (x for ...) are lazy: no list built
* The walrus := to reuse a computed value
"""


def main() -> None:
    print("Topic: list / dict / set comprehensions")

    nums = range(1, 11)
    print(f"squares of evens = {[n * n for n in nums if n % 2 == 0]}")
    print(f"labels = {['even' if n % 2 == 0 else 'odd' for n in range(4)]}")

    words = ["apple", "banana", "avocado", "cherry"]
    lengths = {word: len(word) for word in words}
    print(f"lengths = {lengths}")
    by_letter = {w[0]: w for w in words}  # later keys overwrite earlier ones
    print(f"by first letter = {by_letter}")
    print(f"first letters set = {sorted({w[0] for w in words})}")

    prices = {"pen": 1.5, "book": 12.0, "bag": 30.0}
    swapped = {v: k for k, v in prices.items()}
    print(f"swap keys and values = {swapped}")

    total = sum(p for p in prices.values())  # generator expression, no list
    print(f"total via generator = {total}")

    data = [" 4", "x", "15 ", ""]
    cleaned = [n for s in data if (n := s.strip()).isdigit()]
    print(f"walrus filter = {cleaned}")


if __name__ == "__main__":
    main()
