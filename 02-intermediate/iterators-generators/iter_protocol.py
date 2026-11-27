"""
Topic: iter_protocol | Concept: iterators-generators | Stage: 02-intermediate
Run:   python3 02-intermediate/iterators-generators/iter_protocol.py

Explore:
* Iterable (has __iter__) vs iterator (has __next__)
* iter() and next(), and StopIteration ending a loop
* What a for loop really does
* An iterator is used up after one pass; an iterable gives a fresh one
* Writing a class that follows the protocol
"""


class Countdown:
    """Iterable: each iter() call starts a new countdown."""

    def __init__(self, start: int) -> None:
        self.start = start

    def __iter__(self) -> "CountdownIterator":
        return CountdownIterator(self.start)


class CountdownIterator:
    def __init__(self, current: int) -> None:
        self.current = current

    def __iter__(self) -> "CountdownIterator":
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


def main() -> None:
    print("Topic: the iterator protocol")

    it = iter([10, 20])
    print(f"next: {next(it)}, {next(it)}, default when done: {next(it, 'done')}")

    # What `for x in items` does under the hood
    items = iter("abc")
    while True:
        try:
            x = next(items)
        except StopIteration:
            break
        print(f"  manual loop got {x}")

    cd = Countdown(3)
    print(f"first pass  = {list(cd)}")
    print(f"second pass = {list(cd)} (iterable restarts)")

    once = iter(cd)
    print(f"iterator first pass  = {list(once)}")
    print(f"iterator second pass = {list(once)} (iterator is used up)")


if __name__ == "__main__":
    main()
