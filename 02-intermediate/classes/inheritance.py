"""
Topic: inheritance | Concept: classes | Stage: 02-intermediate
Run:   python3 02-intermediate/classes/inheritance.py

Explore:
* Subclassing and overriding methods
* super() to call the parent implementation
* isinstance() and issubclass()
* Abstract base classes: abc.ABC and @abstractmethod
* Multiple inheritance and the MRO (method resolution order)
"""

from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def area(self) -> float: ...

    def describe(self) -> str:
        return f"{self.name} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        super().__init__("rectangle")
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side: float) -> None:
        super().__init__(side, side)
        self.name = "square"

    def describe(self) -> str:  # override, extending the parent's version
        return super().describe() + " (all sides equal)"


class Loud:
    def speak(self) -> str:
        return "LOUD"


class Quiet:
    def speak(self) -> str:
        return "quiet"


class Mixed(Loud, Quiet):  # Loud comes first in the MRO
    pass


def main() -> None:
    print("Topic: inheritance")

    for shape in [Rectangle(2, 3), Square(4)]:
        print(shape.describe())

    sq = Square(1)
    print(f"isinstance(sq, Rectangle) = {isinstance(sq, Rectangle)}")
    print(f"issubclass(Square, Shape) = {issubclass(Square, Shape)}")

    try:
        Shape("abstract")
    except TypeError as err:
        print(f"Shape() -> TypeError: {err}")

    print(f"Mixed().speak() = {Mixed().speak()}")
    print(f"MRO: {[c.__name__ for c in Mixed.__mro__]}")


if __name__ == "__main__":
    main()
