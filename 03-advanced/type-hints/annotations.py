"""
Topic: annotations | Concept: type-hints | Stage: 03-advanced
Run:   python3 03-advanced/type-hints/annotations.py

Explore:
* Hints for variables, parameters and return values
* Built-in generics: list[int], dict[str, float], tuple[int, ...]
* X | None (Optional) and X | Y (Union), 3.10+
* Literal, TypedDict, Callable, and the `type` alias statement (3.12+)
* Hints are not checked at runtime; run a checker: pip install mypy && mypy file.py
"""

from collections.abc import Callable
from typing import Literal, TypedDict, get_type_hints

type Matrix = list[list[float]]  # type alias (3.12+)


class User(TypedDict):
    name: str
    age: int


def find(users: list[User], name: str) -> User | None:
    for user in users:
        if user["name"] == name:
            return user
    return None


def apply(func: Callable[[int], int], values: tuple[int, ...]) -> list[int]:
    return [func(v) for v in values]


def move(direction: Literal["up", "down"], steps: int = 1) -> str:
    return f"moved {direction} {steps}"


def scale(m: Matrix, k: float) -> Matrix:
    return [[x * k for x in row] for row in m]


def main() -> None:
    print("Topic: type hints")

    users: list[User] = [{"name": "ann", "age": 31}]
    print(f"find(users, 'ann') = {find(users, 'ann')}, find(users, 'zed') = {find(users, 'zed')}")
    print(f"apply(double, (1, 2, 3)) = {apply(lambda v: v * 2, (1, 2, 3))}")
    print(f"move('up', 2) = {move('up', 2)}")
    print(f"scale = {scale([[1, 2], [3, 4]], 0.5)}")

    print(f"hints of find: {get_type_hints(find)}")
    print(f"not enforced: move('sideways') = {move('sideways')}")  # a type checker would flag this


if __name__ == "__main__":
    main()
