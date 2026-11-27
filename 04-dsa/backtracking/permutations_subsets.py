"""
Topic: permutations_subsets | Concept: backtracking | Stage: 04-dsa
Run:   python3 04-dsa/backtracking/permutations_subsets.py

Explore:
* Backtracking: choose, explore, un-choose
* Subsets: each item is in or out -> 2^n results
* Permutations: n! orderings; track which items are used
* Prune early: combination sum stops once the total is too big
* stdlib: itertools.permutations, combinations
"""

import itertools


def subsets(items):
    result, current = [], []

    def backtrack(start):
        result.append(list(current))
        for i in range(start, len(items)):
            current.append(items[i])     # choose
            backtrack(i + 1)             # explore
            current.pop()                # un-choose
    backtrack(0)
    return result


def permutations(items):
    result, current, used = [], [], [False] * len(items)

    def backtrack():
        if len(current) == len(items):
            result.append(tuple(current))
            return
        for i, item in enumerate(items):
            if not used[i]:
                used[i] = True
                current.append(item)
                backtrack()
                current.pop()
                used[i] = False
    backtrack()
    return result


def combination_sum(candidates, target):
    """Combinations (reuse allowed) that add up to target."""
    result, current = [], []
    candidates = sorted(candidates)

    def backtrack(start, remaining):
        if remaining == 0:
            result.append(list(current))
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break  # prune: the rest are bigger still
            current.append(candidates[i])
            backtrack(i, remaining - candidates[i])
            current.pop()
    backtrack(0, target)
    return result


def main() -> None:
    print("Topic: backtracking")
    subs = subsets(["a", "b", "c"])
    print(f"subsets of abc ({len(subs)}): {[''.join(s) for s in subs]}")
    expected = [list(c) for r in range(4) for c in itertools.combinations("abc", r)]
    assert sorted(subs) == sorted(expected)

    perms = permutations([1, 2, 3])
    print(f"permutations of 123 ({len(perms)}): {perms}")
    assert perms == list(itertools.permutations([1, 2, 3]))

    combos = combination_sum([2, 3, 6, 7], 7)
    print(f"combination_sum([2, 3, 6, 7], 7) = {combos}")
    assert combos == [[2, 2, 3], [7]]
    print("all checks passed (matches itertools)")


if __name__ == "__main__":
    main()
