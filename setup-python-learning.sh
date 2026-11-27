#!/bin/bash

# ==============================================================================
# Python Learning Workspace Generator
# ==============================================================================
# Description:
#   Builds a Python learning repo laid out like Go-basics: one folder per
#   stage, one folder per concept, several lesson files per concept. Each
#   lesson is a standalone script with a main() function.
#
# Usage:
#   ./setup-python-learning.sh
#
#   Safe to re-run: existing files and lessons are never overwritten.
#   Add more lessons later with ./new-lesson.sh.
#
# Created: November 27, 2026
# ==============================================================================

set -euo pipefail
cd "$(dirname "$0")"

echo "Starting Python Learning Workspace Setup..."

# --- Workspace files ---
[ -f .gitignore ] || printf '__pycache__/\n*.pyc\n.venv/\n' > .gitignore

[ -f Python-Basics.code-workspace ] || cat > Python-Basics.code-workspace <<'EOF'
{
	"folders": [
		{
			"path": "."
		}
	],
	"settings": {}
}
EOF

# add <stage> <concept> <lesson>  (lesson code on stdin)
add() {
    if [ -e "$1/$2/$3.py" ]; then
        cat > /dev/null
        echo "  skip $1/$2/$3.py (exists)"
        return
    fi
    ./new-lesson.sh "$1" "$2" "$3"
}

# ==============================================================================
# 01-basics
# ==============================================================================

add 01-basics variables variables <<'EOF'
"""
Topic: variables | Concept: variables | Stage: 01-basics
Run:   python3 01-basics/variables/variables.py

Explore:
* Names are labels bound to objects: no declarations, no fixed types
* Rebinding a name to a value of a different type
* Multiple assignment and swapping: a, b = b, a
* Constants are only a convention: UPPER_CASE
* Type hints are not checked at runtime
* `is` and id(): two names can point at the same object
"""

MAX_POINTS = 100_000


def main() -> None:
    print("Topic: variables")

    x = 5
    x = "now a string"  # allowed: the name is simply rebound
    print(f"x = {x!r}, MAX_POINTS = {MAX_POINTS}")

    a, b = 1, 2
    a, b = b, a
    print(f"after swap: a = {a}, b = {b}")

    count: int = "not an int"  # type hints are not enforced
    print(f"count = {count!r}")

    list1 = [1, 2]
    list2 = list1  # the same object, not a copy
    list2.append(3)
    print(f"list1 = {list1}, same object: {list1 is list2}")

    # TODO: add your own experiments here


if __name__ == "__main__":
    main()
EOF

add 01-basics data-types data_types <<'EOF'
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
EOF

add 01-basics operators arithmetic_op <<'EOF'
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
EOF

add 01-basics operators comparison_op <<'EOF'
"""
Topic: comparison_op | Concept: operators | Stage: 01-basics
Run:   python3 01-basics/operators/comparison_op.py

Explore:
* == compares values; `is` compares identity
* Chained comparisons: 0 < x < 100
* True == 1 is True (bool is an int)
* Truthiness: 0, "", [], {}, None are falsy
* `and` / `or` return one of their operands, not just True/False
* 1 == "1" is False, but 1 < "1" raises TypeError
"""


def main() -> None:
    print("Topic: comparison operators")

    a, b = [1, 2], [1, 2]
    print(f"a == b: {a == b}, a is b: {a is b}")

    x = 42
    print(f"0 < {x} < 100: {0 < x < 100}")
    print(f"True == 1: {True == 1}")

    for value in [0, "", [], None, "text", 3]:
        print(f"bool({value!r}) = {bool(value)}")

    name = "" or "default"
    print(f'"" or "default" -> {name!r}')

    try:
        print(1 < "1")
    except TypeError as err:
        print(f"1 < '1' -> TypeError: {err}")


if __name__ == "__main__":
    main()
EOF

add 01-basics control-flow if_else <<'EOF'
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
EOF

add 01-basics control-flow loops <<'EOF'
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
EOF

add 01-basics control-flow match_case <<'EOF'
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
EOF

add 01-basics functions functions <<'EOF'
"""
Topic: functions | Concept: functions | Stage: 01-basics
Run:   python3 01-basics/functions/functions.py

Explore:
* Default values and keyword arguments
* *args and **kwargs
* Keyword-only parameters after a bare *
* The mutable default trap: def f(items=[])
* Returning several values (really a tuple)
* lambda for small one-line functions
"""


def add(a, b=10):
    return a + b


def total(*args, **kwargs):
    return sum(args), kwargs


def greet(name, *, loud=False):
    text = f"hello {name}"
    return text.upper() if loud else text


def bad_append(item, items=[]):  # the default list is shared across calls
    items.append(item)
    return items


def good_append(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


def min_max(values):
    return min(values), max(values)


def main() -> None:
    print("Topic: functions")

    print(f"add(2) = {add(2)}, add(2, b=3) = {add(2, b=3)}")
    print(f"total(1, 2, 3, unit='kg') = {total(1, 2, 3, unit='kg')}")
    print(f"greet('ann', loud=True) = {greet('ann', loud=True)}")
    # greet("ann", True)  # TypeError: loud is keyword-only

    bad_append(1)
    print(f"bad_append(2) = {bad_append(2)}")  # [1, 2]: surprise
    good_append(1)
    print(f"good_append(2) = {good_append(2)}")  # [2]

    lo, hi = min_max([4, 9, 1, 7])
    print(f"min = {lo}, max = {hi}")

    square = lambda x: x * x  # noqa: E731
    print(f"square(5) = {square(5)}")


if __name__ == "__main__":
    main()
EOF

add 01-basics strings strings <<'EOF'
"""
Topic: strings | Concept: strings | Stage: 01-basics
Run:   python3 01-basics/strings/strings.py

Explore:
* Strings are immutable: s[0] = "h" raises TypeError
* Indexing and slicing: s[0], s[-1], s[1:4], s[::-1]
* f-strings with format specs: {pi:.2f}, {n:>5}
* Methods: upper, strip, split, join, replace, find, startswith
* len() counts characters (code points), not bytes

Exercise: redo the Go string exercises here (palindrome, roman_to_int,
longest_common_prefix) with ./new-lesson.sh 01-basics strings <name>
"""


def main() -> None:
    print("Topic: strings")

    s = "Hello, world"
    print(f"s[0] = {s[0]!r}, s[-1] = {s[-1]!r}, s[0:5] = {s[0:5]!r}, s[::-1] = {s[::-1]!r}")

    try:
        s[0] = "h"
    except TypeError as err:
        print(f"s[0] = 'h' -> TypeError: {err}")

    pi = 3.14159
    print(f"|{pi:.2f}|{42:>5}|{'left':<6}|")

    words = "a,b,c".split(",")
    print(f"split -> {words}, join -> {'-'.join(words)!r}")

    word = "नमस्ते"
    print(f"{word}: {len(word)} chars, {len(word.encode())} bytes")


if __name__ == "__main__":
    main()
EOF

add 01-basics collections lists <<'EOF'
"""
Topic: lists | Concept: collections | Stage: 01-basics
Run:   python3 01-basics/collections/lists.py

Explore:
* Mutable, ordered, can mix types
* append, extend, insert, pop, remove
* Slicing makes a copy; plain assignment does not
* List comprehensions: [x * 2 for x in nums if x > 1]
* sorted() returns a new list; .sort() sorts in place
"""


def main() -> None:
    print("Topic: lists")

    nums = [3, 1, 2]
    nums.append(4)
    last = nums.pop()
    print(f"nums = {nums}, popped = {last}")

    copy = nums[:]
    copy.append(99)
    print(f"nums = {nums}, copy = {copy}")

    evens_squared = [x * x for x in range(10) if x % 2 == 0]
    print(f"evens squared = {evens_squared}")

    print(f"sorted(nums) = {sorted(nums)}, nums unchanged = {nums}")
    nums.sort(reverse=True)
    print(f"after nums.sort(reverse=True) = {nums}")


if __name__ == "__main__":
    main()
EOF

add 01-basics collections dicts <<'EOF'
"""
Topic: dicts | Concept: collections | Stage: 01-basics
Run:   python3 01-basics/collections/dicts.py

Explore:
* Key-value pairs; insertion-ordered since Python 3.7
* d[key] raises KeyError; d.get(key, default) does not
* Iterating with .items(), .keys(), .values()
* Counting with .get() or collections.Counter
* Dict comprehensions
"""

from collections import Counter


def main() -> None:
    print("Topic: dicts")

    scores = {"blue": 10, "red": 50}
    print(f"blue = {scores['blue']}, green = {scores.get('green', 0)}")

    for team, score in scores.items():
        print(f"{team}: {score}")

    counts = {}
    for c in "hello":
        counts[c] = counts.get(c, 0) + 1
    print(f"manual counts = {counts}")
    print(f"Counter       = {Counter('hello')}")

    squares = {n: n * n for n in range(4)}
    print(f"squares = {squares}")


if __name__ == "__main__":
    main()
EOF

add 01-basics collections tuples_sets <<'EOF'
"""
Topic: tuples_sets | Concept: collections | Stage: 01-basics
Run:   python3 01-basics/collections/tuples_sets.py

Explore:
* Tuples are immutable sequences; a one-element tuple needs a comma: (1,)
* Tuple unpacking, including *rest
* Sets hold unique values in no fixed order; membership tests are fast
* Set operations: | (union), & (intersection), - (difference), ^ (symmetric)
"""


def main() -> None:
    print("Topic: tuples and sets")

    point = (3, 4)
    x, y = point
    print(f"point = {point}, x = {x}, y = {y}, type((1,)) = {type((1,)).__name__}")

    first, *rest = [1, 2, 3, 4]
    print(f"first = {first}, rest = {rest}")

    a = {1, 2, 3}
    b = {2, 3, 4}
    print(f"a | b = {a | b}, a & b = {a & b}, a - b = {a - b}, a ^ b = {a ^ b}")
    print(f"unique letters in 'banana' = {sorted(set('banana'))}")


if __name__ == "__main__":
    main()
EOF

echo "Setup Complete!"
echo ""
echo "Next steps:"
echo "  python3 01-basics/variables/variables.py"
echo "  ./new-lesson.sh 01-basics operators bitwise_op"
