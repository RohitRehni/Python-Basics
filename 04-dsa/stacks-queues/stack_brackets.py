"""
Topic: stack_brackets | Concept: stacks-queues | Stage: 04-dsa
Run:   python3 04-dsa/stacks-queues/stack_brackets.py

Explore:
* Stack = last in, first out; push/pop at one end in O(1)
* A Python list is a fine stack: append() and pop()
* Balanced brackets: push openers, pop and compare on closers
* Evaluate postfix (Reverse Polish) expressions with a stack
* Monotonic stack: "next greater element" in O(n)
"""


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1] if self._items else None

    def __len__(self):
        return len(self._items)


PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text):
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in PAIRS:
            if not len(stack) or stack.pop() != PAIRS[ch]:
                return False
    return len(stack) == 0


def eval_postfix(tokens):
    stack = Stack()
    ops = {"+": lambda a, b: a + b, "-": lambda a, b: a - b,
           "*": lambda a, b: a * b, "/": lambda a, b: a / b}
    for tok in tokens.split():
        if tok in ops:
            b, a = stack.pop(), stack.pop()
            stack.push(ops[tok](a, b))
        else:
            stack.push(float(tok))
    return stack.pop()


def next_greater(nums):
    result = [-1] * len(nums)
    stack = []  # indexes whose next greater value is not known yet
    for i, n in enumerate(nums):
        while stack and nums[stack[-1]] < n:
            result[stack.pop()] = n
        stack.append(i)
    return result


def main() -> None:
    print("Topic: stacks")
    cases = {"([]{})": True, "([)]": False, "((": False, "": True, "a(b[c]d)e": True}
    for text, expected in cases.items():
        got = is_balanced(text)
        assert got == expected
        print(f"is_balanced({text!r:<12}) = {got}")

    expr = "3 4 + 2 *"
    print(f"postfix {expr!r} = {eval_postfix(expr)}")
    assert eval_postfix(expr) == 14

    nums = [2, 7, 3, 5, 4, 6, 8]
    print(f"next_greater({nums}) = {next_greater(nums)}")
    assert next_greater(nums) == [7, 8, 5, 6, 6, 8, -1]
    print("all checks passed")


if __name__ == "__main__":
    main()
