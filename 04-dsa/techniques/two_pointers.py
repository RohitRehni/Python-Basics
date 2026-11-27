"""
Topic: two_pointers | Concept: techniques | Stage: 04-dsa
Run:   python3 04-dsa/techniques/two_pointers.py

Explore:
* Two indexes moving through the data replace a nested loop: O(n^2) -> O(n)
* Opposite ends on sorted data: pair with a target sum, container with most water
* Same direction (slow/fast): remove duplicates in place, partition
* Palindrome check from both ends
"""

import itertools
import random


def pair_with_sum(sorted_nums, target):
    lo, hi = 0, len(sorted_nums) - 1
    while lo < hi:
        total = sorted_nums[lo] + sorted_nums[hi]
        if total == target:
            return sorted_nums[lo], sorted_nums[hi]
        if total < target:
            lo += 1
        else:
            hi -= 1
    return None


def dedupe_sorted(nums):
    """Remove duplicates in place; return the new length."""
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


def is_palindrome(text):
    chars = [c.lower() for c in text if c.isalnum()]
    lo, hi = 0, len(chars) - 1
    while lo < hi:
        if chars[lo] != chars[hi]:
            return False
        lo, hi = lo + 1, hi - 1
    return True


def max_water(heights):
    lo, hi, best = 0, len(heights) - 1, 0
    while lo < hi:
        best = max(best, (hi - lo) * min(heights[lo], heights[hi]))
        if heights[lo] < heights[hi]:
            lo += 1
        else:
            hi -= 1
    return best


def main() -> None:
    print("Topic: two pointers")
    nums = [1, 2, 4, 7, 11, 15]
    print(f"pair summing to 15 in {nums}: {pair_with_sum(nums, 15)}")
    data = [1, 1, 2, 3, 3, 3, 4]
    n = dedupe_sorted(data)
    print(f"dedupe in place -> {data[:n]}")
    assert data[:n] == [1, 2, 3, 4]
    for text in ("A man, a plan, a canal: Panama", "hello"):
        print(f"is_palindrome({text!r}) = {is_palindrome(text)}")
    heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    print(f"max water for {heights}: {max_water(heights)}")
    assert max_water(heights) == 49

    rng = random.Random(2)
    for _ in range(300):
        arr = sorted(rng.sample(range(100), 10))
        target = rng.randint(0, 200)
        has_pair = any(a + b == target for a, b in itertools.combinations(arr, 2))
        assert (pair_with_sum(arr, target) is not None) == has_pair
    print("all checks passed (300 random cases match the O(n^2) check)")


if __name__ == "__main__":
    main()
