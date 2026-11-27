"""
Topic: binary_search | Concept: searching | Stage: 04-dsa
Run:   python3 04-dsa/searching/binary_search.py

Explore:
* Needs sorted input; halves the range each step: O(log n) time
* Iterative version: O(1) space; recursive version: O(log n) stack
* lower_bound (first index >= target) vs upper_bound (first index > target)
* Off-by-one traps: lo <= hi vs lo < hi, mid = lo + (hi - lo) // 2
* stdlib: bisect.bisect_left / bisect_right
"""

import bisect


def binary_search(items, target):
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def binary_search_recursive(items, target, lo=0, hi=None):
    if hi is None:
        hi = len(items) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search_recursive(items, target, mid + 1, hi)
    return binary_search_recursive(items, target, lo, mid - 1)


def lower_bound(items, target):
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(items, target):
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def main() -> None:
    print("Topic: binary search")
    nums = [1, 3, 3, 3, 5, 8, 13, 21]
    for target in (8, 21, 1, 4):
        idx = binary_search(nums, target)
        print(f"binary_search({target}) = {idx}, recursive = {binary_search_recursive(nums, target)}")
        assert (idx != -1) == (target in nums)
        if idx != -1:
            assert nums[idx] == target
    for target in (3, 4, 0, 30):
        lb, ub = lower_bound(nums, target), upper_bound(nums, target)
        assert lb == bisect.bisect_left(nums, target)
        assert ub == bisect.bisect_right(nums, target)
        print(f"target {target}: lower_bound = {lb}, upper_bound = {ub}, count = {ub - lb}")
    print("all checks passed (matches bisect)")


if __name__ == "__main__":
    main()
