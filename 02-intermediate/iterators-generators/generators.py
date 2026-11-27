"""
Topic: generators | Concept: iterators-generators | Stage: 02-intermediate
Run:   python3 02-intermediate/iterators-generators/generators.py

Explore:
* yield turns a function into a generator: values are produced lazily
* State is kept between next() calls
* Infinite generators are fine if you only take what you need
* yield from to delegate to another iterable
* Generator pipelines: each stage pulls from the one before
"""

from collections.abc import Iterator


def countdown(n: int) -> Iterator[int]:
    print("  (generator started)")
    while n > 0:
        yield n
        n -= 1


def fibonacci() -> Iterator[int]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def chain_all(*iterables) -> Iterator:
    for it in iterables:
        yield from it


def main() -> None:
    print("Topic: generators")

    gen = countdown(3)
    print(f"created {type(gen).__name__}, nothing ran yet")
    print(f"next -> {next(gen)}, rest -> {list(gen)}")

    fib = fibonacci()
    print(f"first 10 fibonacci = {[next(fib) for _ in range(10)]}")

    print(f"yield from = {list(chain_all([1, 2], 'ab', range(2)))}")

    lines = ["10", "x", "25", "", "7"]
    numbers = (int(s) for s in lines if s.isdigit())
    doubled = (n * 2 for n in numbers)
    print(f"pipeline result = {list(doubled)}")


if __name__ == "__main__":
    main()
