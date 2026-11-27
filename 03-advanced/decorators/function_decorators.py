"""
Topic: function_decorators | Concept: decorators | Stage: 03-advanced
Run:   python3 03-advanced/decorators/function_decorators.py

Explore:
* Functions are objects: pass them, return them, store them
* A closure remembers variables from the function that created it
* A decorator takes a function and returns a new one
* @decorator is shorthand for func = decorator(func)
* Stacking decorators: the one nearest the def is applied first
"""

import time


def make_multiplier(k: int):
    def multiply(x: int) -> int:
        return x * k  # k is remembered: a closure

    return multiply


def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"  [timed] {func.__name__} took {(time.perf_counter() - start) * 1000:.2f} ms")
        return result

    return wrapper


def logged(func):
    def wrapper(*args, **kwargs):
        print(f"  [logged] calling {func.__name__}{args}")
        return func(*args, **kwargs)

    return wrapper


@logged
@timed  # applied first; logged wraps the timed version
def slow_add(a: int, b: int) -> int:
    time.sleep(0.05)
    return a + b


def main() -> None:
    print("Topic: function decorators")

    triple = make_multiplier(3)
    print(f"triple(5) = {triple(5)}, closure cell = {triple.__closure__[0].cell_contents}")

    ops = {"double": make_multiplier(2), "square": lambda x: x * x}
    print(f"functions in a dict: {[(name, fn(4)) for name, fn in ops.items()]}")

    print(f"slow_add(2, 3) = {slow_add(2, 3)}")

    def shout(text: str) -> str:
        return text.upper()

    manual = logged(shout)  # what @logged does
    print(f"manual decoration -> {manual('hi')}")
    print(f"name without functools.wraps: {slow_add.__name__!r} (see wraps_demo.py)")


if __name__ == "__main__":
    main()
