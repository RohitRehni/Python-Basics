"""
Topic: match_case | Concept: control-flow | Stage: 01-basics
Run:   python3 01-basics/control-flow/match_case.py

Explore:
* match / case (Python 3.10+): structural pattern matching
* Literal, OR (|) and capture patterns; guards with if
* Matching sequences and dicts by shape
* _ as the catch-all
"""


def classify(n: int) -> str:
    match n:
        case 0:
            return "zero"
        case 1 | 2 | 3:
            return "small"
        case x if x < 0:
            return "negative"
        case x if x % 2 == 0:
            return "even"
        case _:
            return "odd"


def describe(point) -> str:
    match point:
        case (0, 0):
            return "origin"
        case (x, 0):
            return f"on the x axis at {x}"
        case {"x": x, "y": y}:
            return f"dict point ({x}, {y})"
        case _:
            return "something else"


def main() -> None:
    print("Topic: match / case")
    for n in [-5, 0, 2, 10, 11]:
        print(f"{n} is {classify(n)}")
    for p in [(0, 0), (4, 0), {"x": 1, "y": 2}, "text"]:
        print(f"{p!r}: {describe(p)}")


if __name__ == "__main__":
    main()
