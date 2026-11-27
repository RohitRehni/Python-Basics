"""
Topic: with_statement | Concept: context-managers | Stage: 03-advanced
Run:   python3 03-advanced/context-managers/with_statement.py

Explore:
* `with` calls __enter__ on the way in and __exit__ on the way out
* __exit__ runs even when the block raises
* __exit__ returning True swallows the exception
* The value from __enter__ is what `as` binds
* Several managers in one with statement
"""

import time


class Timer:
    def __enter__(self) -> "Timer":
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.ms = (time.perf_counter() - self.start) * 1000
        print(f"  [Timer] block took {self.ms:.1f} ms")
        return False  # do not hide exceptions


class Suppress:
    def __init__(self, *exceptions) -> None:
        self.exceptions = exceptions

    def __enter__(self) -> None:
        return None

    def __exit__(self, exc_type, exc, tb) -> bool:
        if exc_type and issubclass(exc_type, self.exceptions):
            print(f"  [Suppress] swallowed {exc_type.__name__}: {exc}")
            return True
        return False


class Resource:
    def __init__(self, name: str) -> None:
        self.name = name

    def __enter__(self) -> "Resource":
        print(f"  open {self.name}")
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        print(f"  close {self.name} (error: {exc_type.__name__ if exc_type else None})")
        return False


def main() -> None:
    print("Topic: the with statement")

    with Timer() as t:
        time.sleep(0.05)
    print(f"t.ms is available after the block: {t.ms > 0}")

    with Suppress(KeyError):
        {}["missing"]
    print("still running after the suppressed KeyError")

    try:
        with Resource("db"), Resource("file"):
            raise ValueError("boom")
    except ValueError as err:
        print(f"ValueError reached us after both closed (in reverse order): {err}")


if __name__ == "__main__":
    main()
