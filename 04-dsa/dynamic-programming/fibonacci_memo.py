"""
Topic: fibonacci_memo | Concept: dynamic-programming | Stage: 04-dsa
Run:   python3 04-dsa/dynamic-programming/fibonacci_memo.py

Explore:
* Naive recursion recomputes the same subproblems: O(2^n) calls
* Memoisation (top-down): cache each answer, O(n) time and space
* Tabulation (bottom-up): fill a table from the smallest case
* Space optimisation: keep only the last two values, O(1) space
* functools.cache does the memoisation for you
* Climbing stairs (1 or 2 steps at a time) is Fibonacci in disguise
"""

from functools import cache

calls = 0


def fib_naive(n):
    global calls
    calls += 1
    return n if n < 2 else fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n, memo=None):
    memo = {} if memo is None else memo
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_table(n):
    table = [0, 1] + [0] * max(0, n - 1)
    for i in range(2, n + 1):
        table[i] = table[i - 1] + table[i - 2]
    return table[n]


def fib_two_vars(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


@cache
def fib_cached(n):
    return n if n < 2 else fib_cached(n - 1) + fib_cached(n - 2)


def climb_stairs(n):
    """Ways to climb n steps taking 1 or 2 at a time."""
    return fib_two_vars(n + 1)


def main() -> None:
    print("Topic: Fibonacci and memoisation")
    print(f"fib_naive(20) = {fib_naive(20)} using {calls} calls")
    for f in (fib_memo, fib_table, fib_two_vars, fib_cached):
        print(f"{f.__name__:<13}(90) = {f(90)}")
        assert f(90) == 2880067194370816120
    print(f"ways to climb 10 stairs = {climb_stairs(10)}")
    assert climb_stairs(10) == 89
    assert [fib_two_vars(i) for i in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    print("all checks passed")


if __name__ == "__main__":
    main()
