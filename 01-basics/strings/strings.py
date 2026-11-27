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
