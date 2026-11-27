"""
Topic: unittest_basics | Concept: testing | Stage: 02-intermediate
Run:   python3 02-intermediate/testing/unittest_basics.py

Explore:
* unittest.TestCase classes; methods starting with test_ are tests
* assertEqual, assertTrue, assertIn, assertRaises (as a context manager)
* setUp() runs before every test
* subTest() for table-driven cases that report each failure separately
* Running: python3 -m unittest discover, or unittest.main() from the file
"""

import unittest


def is_palindrome(text: str) -> bool:
    cleaned = "".join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]


class Stack:
    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()


class TestPalindrome(unittest.TestCase):
    def test_cases(self) -> None:
        cases = [("racecar", True), ("A man, a plan, a canal: Panama", True), ("hello", False), ("", True)]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(is_palindrome(text), expected)


class TestStack(unittest.TestCase):
    def setUp(self) -> None:
        self.stack = Stack()

    def test_push_pop(self) -> None:
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.pop(), 2)

    def test_pop_empty_raises(self) -> None:
        with self.assertRaises(IndexError):
            self.stack.pop()


def main() -> None:
    print("Topic: unittest")
    result = unittest.main(argv=["unittest_basics", "-v"], exit=False).result
    print(f"ran {result.testsRun} tests, failures = {len(result.failures)}, errors = {len(result.errors)}")


if __name__ == "__main__":
    main()
