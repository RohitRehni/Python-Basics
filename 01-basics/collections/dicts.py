"""
Topic: dicts | Concept: collections | Stage: 01-basics
Run:   python3 01-basics/collections/dicts.py

Explore:
* Key-value pairs; insertion-ordered since Python 3.7
* d[key] raises KeyError; d.get(key, default) does not
* Iterating with .items(), .keys(), .values()
* Counting with .get() or collections.Counter
* Dict comprehensions
"""

from collections import Counter


def main() -> None:
    print("Topic: dicts")

    scores = {"blue": 10, "red": 50}
    print(f"blue = {scores['blue']}, green = {scores.get('green', 0)}")

    for team, score in scores.items():
        print(f"{team}: {score}")

    counts = {}
    for c in "hello":
        counts[c] = counts.get(c, 0) + 1
    print(f"manual counts = {counts}")
    print(f"Counter       = {Counter('hello')}")

    squares = {n: n * n for n in range(4)}
    print(f"squares = {squares}")


if __name__ == "__main__":
    main()
