"""
Topic: try_except | Concept: exceptions | Stage: 02-intermediate
Run:   python3 02-intermediate/exceptions/try_except.py

Explore:
* try / except / else / finally, and the order they run in
* Catching several types: except (A, B)
* `as err` to inspect the exception
* raise to re-raise; raise ... from ... to chain the cause
* EAFP ("ask forgiveness") vs LBYL ("look before you leap")
"""


def parse_age(text: str) -> int:
    try:
        age = int(text)
    except ValueError as err:
        raise ValueError(f"not a number: {text!r}") from err
    if age < 0:
        raise ValueError("age cannot be negative")
    return age


def divide(a: float, b: float) -> None:
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"  {a} / {b}: cannot divide by zero")
    else:  # runs only when no exception was raised
        print(f"  {a} / {b} = {result}")
    finally:  # always runs
        print("  finally: done")


def main() -> None:
    print("Topic: try / except")

    divide(10, 2)
    divide(1, 0)

    for text in ["42", "abc", "-1"]:
        try:
            print(f"parse_age({text!r}) = {parse_age(text)}")
        except ValueError as err:
            cause = f" (caused by {err.__cause__!r})" if err.__cause__ else ""
            print(f"parse_age({text!r}) failed: {err}{cause}")

    data = {"a": 1}
    try:
        data["b"]
    except (KeyError, IndexError) as err:
        print(f"caught {type(err).__name__}: {err}")

    # EAFP: just try it
    value = data.get("b", "missing")  # or: LBYL with `if "b" in data`
    print(f"data.get('b', 'missing') = {value}")


if __name__ == "__main__":
    main()
