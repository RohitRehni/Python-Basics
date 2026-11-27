"""
Topic: decorators_with_args | Concept: decorators | Stage: 03-advanced
Run:   python3 03-advanced/decorators/decorators_with_args.py

Explore:
* A decorator with arguments is a function that returns a decorator
* Three levels: config -> decorator(func) -> wrapper(*args)
* retry(times=3) and a registry that collects functions
* Class-based decorators using __call__ and keeping state
"""

import functools


def retry(times: int, exceptions: tuple = (Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as err:
                    print(f"  attempt {attempt}/{times} failed: {err}")
            raise RuntimeError(f"{func.__name__} failed {times} times")

        return wrapper

    return decorator


HANDLERS = {}


def register(command: str):
    def decorator(func):
        HANDLERS[command] = func
        return func  # unchanged: we only record it

    return decorator


class CountCalls:
    def __init__(self, func) -> None:
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)


attempts = {"n": 0}


@retry(times=3, exceptions=(ConnectionError,))
def flaky_fetch() -> str:
    attempts["n"] += 1
    if attempts["n"] < 3:
        raise ConnectionError("server busy")
    return "data"


@register("hello")
def say_hello() -> str:
    return "hi there"


@register("bye")
def say_bye() -> str:
    return "goodbye"


@CountCalls
def ping() -> str:
    return "pong"


def main() -> None:
    print("Topic: decorators with arguments")

    print(f"flaky_fetch() = {flaky_fetch()}")
    print(f"registered: {list(HANDLERS)} -> HANDLERS['bye']() = {HANDLERS['bye']()}")

    for _ in range(3):
        ping()
    print(f"ping called {ping.calls} times, name = {ping.__name__}")


if __name__ == "__main__":
    main()
