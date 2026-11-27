"""
Topic: dataclass_demo | Concept: classes | Stage: 02-intermediate
Run:   python3 02-intermediate/classes/dataclass_demo.py

Explore:
* @dataclass writes __init__, __repr__ and __eq__ for you
* Default values and field(default_factory=list) for mutable defaults
* frozen=True for immutable (and hashable) records
* order=True for sorting, __post_init__ for validation
* replace() and asdict()
"""

from dataclasses import asdict, dataclass, field, replace


@dataclass
class Item:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)  # never use tags=[]

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError(f"price must be >= 0, got {self.price}")


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int = 0


def main() -> None:
    print("Topic: dataclasses")

    pen = Item("pen", 1.5)
    pen.tags.append("office")
    print(f"pen = {pen}")
    print(f"equal by value: {Item('cup', 3.0) == Item('cup', 3.0)}")
    print(f"asdict(pen) = {asdict(pen)}")

    try:
        Item("bad", -1)
    except ValueError as err:
        print(f"__post_init__ validation: {err}")

    v = Version(1, 2)
    try:
        v.major = 2  # type: ignore[misc]
    except AttributeError as err:
        print(f"frozen -> {type(err).__name__}: {err}")
    print(f"replace(v, minor=3) = {replace(v, minor=3)}")
    print(f"sorted = {sorted([Version(2), Version(1, 5), Version(1)])}")
    print(f"hashable: {len({Version(1), Version(1)})}")


if __name__ == "__main__":
    main()
