"""
Topic: arithmetic_op | Concept: operators | Stage: 01-basics
Run:   python3 01-basics/operators/arithmetic_op.py

Explore:
* / always returns a float; // is floor division
* % with negative numbers takes the divisor's sign (Go and Rust differ)
* ** for powers, divmod() for quotient and remainder together
* No ++ or --: use += 1
* Floating-point surprises: 0.1 + 0.2
* Dividing by zero raises ZeroDivisionError
"""


def main() -> None:
    print("Topic: arithmetic operators")

    print(f"7 / 2 = {7 / 2}")
    print(f"7 // 2 = {7 // 2}, -7 // 2 = {-7 // 2}")  # 3 and -4 (floors)
    print(f"-7 % 3 = {-7 % 3}")  # 2 (Go and Rust give -1)
    print(f"2 ** 10 = {2 ** 10}, divmod(17, 5) = {divmod(17, 5)}")

    i = 10
    i += 1  # i++ is a syntax error
    print(f"i = {i}")

    print(f"0.1 + 0.2 = {0.1 + 0.2}")

    try:
        print(1 / 0)
    except ZeroDivisionError as err:
        print(f"1 / 0 -> ZeroDivisionError: {err}")


if __name__ == "__main__":
    main()
