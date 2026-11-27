"""
Topic: loops | Concept: control-flow | Stage: 01-basics
Run:   python3 01-basics/control-flow/loops.py

Explore:
* for iterates over any iterable; range(start, stop, step)
* enumerate() for index and value, zip() to walk lists together
* while, break, continue
* for ... else: the else runs only when the loop did not break
"""


def main() -> None:
    print("Topic: loops")

    for i in range(3, 0, -1):
        print(i, end=" ")
    print("liftoff")

    for idx, fruit in enumerate(["apple", "banana"], start=1):
        print(f"{idx}. {fruit}")

    for name, score in zip(["ann", "bob"], [90, 75]):
        print(f"{name}: {score}")

    n = 10
    while n > 0:
        n -= 3
    print(f"n after while = {n}")

    for candidate in [4, 6, 9]:
        if candidate % 2:
            print(f"first odd = {candidate}")
            break
    else:
        print("no odd number found")


if __name__ == "__main__":
    main()
