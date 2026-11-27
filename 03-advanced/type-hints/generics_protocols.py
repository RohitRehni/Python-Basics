"""
Topic: generics_protocols | Concept: type-hints | Stage: 03-advanced
Run:   python3 03-advanced/type-hints/generics_protocols.py

Explore:
* Generic functions and classes with the 3.12 syntax: def first[T](...), class Box[T]
* Bounds: [T: (int, float)] or [T: SomeBase]
* Protocol: structural typing ("duck typing" a checker understands)
* @runtime_checkable lets isinstance() test a Protocol (methods only)
"""

from typing import Protocol, runtime_checkable


def first[T](items: list[T]) -> T:
    return items[0]


def largest[N: (int, float)](a: N, b: N) -> N:
    return a if a > b else b


class Stack[T]:
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)


@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str: ...


class Circle:  # never mentions Drawable, but matches it
    def draw(self) -> str:
        return "()"


class Square:
    def draw(self) -> str:
        return "[]"


class Text:
    pass


def render(shapes: list[Drawable]) -> str:
    return " ".join(shape.draw() for shape in shapes)


def main() -> None:
    print("Topic: generics and protocols")

    print(f"first(['a', 'b']) = {first(['a', 'b'])}, largest(3, 7) = {largest(3, 7)}")

    stack: Stack[int] = Stack()
    stack.push(1)
    stack.push(2)
    print(f"Stack[int] pop = {stack.pop()}, len = {len(stack)}")
    print(f"type params of Stack = {Stack.__type_params__}")

    print(f"render = {render([Circle(), Square()])}")
    for obj in (Circle(), Text()):
        print(f"isinstance({type(obj).__name__}(), Drawable) = {isinstance(obj, Drawable)}")


if __name__ == "__main__":
    main()
