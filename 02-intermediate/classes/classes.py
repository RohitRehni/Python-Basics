"""
Topic: classes | Concept: classes | Stage: 02-intermediate
Run:   python3 02-intermediate/classes/classes.py

Explore:
* class, __init__ and self
* Instance attributes vs class attributes (shared by all instances)
* Methods, @classmethod (alternative constructors) and @staticmethod
* __repr__ for a readable debug view
* Everything is public; a leading _ is only a "private" convention
"""


class Dog:
    species = "Canis familiaris"  # class attribute: shared
    count = 0

    def __init__(self, name: str, age: int) -> None:
        self.name = name  # instance attributes: per object
        self.age = age
        Dog.count += 1

    def bark(self) -> str:
        return f"{self.name} says woof"

    @classmethod
    def from_string(cls, text: str) -> "Dog":
        name, age = text.split("-")
        return cls(name, int(age))

    @staticmethod
    def is_puppy_age(age: int) -> bool:
        return age < 2

    def __repr__(self) -> str:
        return f"Dog(name={self.name!r}, age={self.age})"


def main() -> None:
    print("Topic: classes")

    rex = Dog("Rex", 3)
    bella = Dog.from_string("Bella-1")
    print(f"rex = {rex}, bella = {bella}")
    print(rex.bark())
    print(f"species shared: {rex.species == bella.species}, Dog.count = {Dog.count}")
    print(f"Dog.is_puppy_age(bella.age) = {Dog.is_puppy_age(bella.age)}")

    rex.nickname = "R"  # attributes can be added at runtime
    print(f"rex.__dict__ = {rex.__dict__}")


if __name__ == "__main__":
    main()
