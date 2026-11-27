"""
Topic: if_else | Concept: control-flow | Stage: 01-basics
Run:   python3 01-basics/control-flow/if_else.py

Explore:
* if / elif / else; indentation marks the block
* Conditional expression: a if cond else b
* Truthy and falsy values as conditions
"""


def main() -> None:
    print("Topic: if / else")

    number = 7
    if number % 2 == 0:
        print(f"{number} is even")
    elif number > 5:
        print(f"{number} is odd and greater than 5")
    else:
        print(f"{number} is odd")

    size = "big" if number > 5 else "small"
    print(f"size = {size}")

    items = []
    if not items:
        print("items is empty (an empty list is falsy)")


if __name__ == "__main__":
    main()
