"""
Topic: data_types | Concept: data-types | Stage: 01-basics
Run:   python3 01-basics/data-types/data_types.py

Explore:
* int has unlimited precision
* float is a 64-bit IEEE 754 double; complex is built in
* bool is a subclass of int (True + True == 2)
* None and its type, NoneType
* type() vs isinstance()
* Conversions: int("42"), float("3.5"), str(7); int(3.9) truncates
"""


def main() -> None:
    print("Topic: data-types")

    print(f"2 ** 100 = {2 ** 100}")
    print(f"(1 + 2j) * 1j = {(1 + 2j) * 1j}")
    print(f"True + True = {True + True}, isinstance(True, int) = {isinstance(True, int)}")
    print(f"type(None) = {type(None).__name__}")
    print(f'int("42") + 1 = {int("42") + 1}, int(3.9) = {int(3.9)}')
    print(f"round(2.5) = {round(2.5)}")  # 2: rounds half to even


if __name__ == "__main__":
    main()
