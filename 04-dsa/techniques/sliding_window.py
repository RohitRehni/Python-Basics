"""
Topic: sliding_window | Concept: techniques | Stage: 04-dsa
Run:   python3 04-dsa/techniques/sliding_window.py

Explore:
* Keep a running window instead of recomputing every subarray: O(n)
* Fixed size: add the new item, drop the oldest (moving average)
* Variable size: grow the right edge, shrink the left while invalid
* Longest substring without repeats: remember each char's last index
* Sliding maximum with a monotonic deque
"""

import random
from collections import deque


def max_sum_window(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best


def longest_unique_substring(text):
    last_seen, start, best = {}, 0, ""
    for i, ch in enumerate(text):
        if last_seen.get(ch, -1) >= start:
            start = last_seen[ch] + 1
        last_seen[ch] = i
        if i - start + 1 > len(best):
            best = text[start:i + 1]
    return best


def shortest_subarray_at_least(nums, target):
    """Length of the shortest run of positive numbers summing to >= target."""
    best, total, left = float("inf"), 0, 0
    for right, n in enumerate(nums):
        total += n
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == float("inf") else best


def sliding_max(nums, k):
    dq, out = deque(), []  # indexes, values decreasing
    for i, n in enumerate(nums):
        while dq and nums[dq[-1]] <= n:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


def main() -> None:
    print("Topic: sliding window")
    nums = [2, 1, 5, 1, 3, 2]
    print(f"max sum of 3 in a row in {nums}: {max_sum_window(nums, 3)}")
    for text in ("abcabcbb", "pwwkew", "bbbb"):
        print(f"longest unique substring of {text!r}: {longest_unique_substring(text)!r}")
    print(f"shortest run >= 7 in [2, 3, 1, 2, 4, 3]: {shortest_subarray_at_least([2, 3, 1, 2, 4, 3], 7)}")
    readings = [1, 3, -1, -3, 5, 3, 6, 7]
    print(f"sliding max (k=3) of {readings}: {sliding_max(readings, 3)}")

    rng = random.Random(4)
    for _ in range(300):
        arr = [rng.randint(-10, 10) for _ in range(rng.randint(3, 20))]
        k = rng.randint(1, len(arr))
        assert max_sum_window(arr, k) == max(sum(arr[i:i + k]) for i in range(len(arr) - k + 1))
        assert sliding_max(arr, k) == [max(arr[i:i + k]) for i in range(len(arr) - k + 1)]
    print("all checks passed (300 random cases match brute force)")


if __name__ == "__main__":
    main()
