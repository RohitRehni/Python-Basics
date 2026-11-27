"""
Topic: linear_search | Concept: searching | Stage: 04-dsa
Run:   python3 04-dsa/searching/linear_search.py

Explore:
* Linear search checks every item: O(n) time, O(1) extra space
* Works on unsorted data and on any iterable
* Early exit on the first match; "find all" must scan everything
* Sentinel trick: append the target so the loop needs no bounds check
"""


def linear_search(items, target):
    """Return the index of the first match, or -1."""
    for i, value in enumerate(items):
        if value == target:
            return i
    return -1


def find_all(items, target):
    return [i for i, value in enumerate(items) if value == target]


def sentinel_search(items, target):
    data = list(items) + [target]
    i = 0
    while data[i] != target:
        i += 1
    return i if i < len(items) else -1


def main() -> None:
    print("Topic: linear search")
    nums = [7, 3, 9, 3, 1, 8]
    for target in (9, 3, 42):
        idx = linear_search(nums, target)
        expected = nums.index(target) if target in nums else -1
        assert idx == expected == sentinel_search(nums, target)
        print(f"linear_search({nums}, {target}) = {idx}")
    print(f"find_all 3 -> {find_all(nums, 3)}")
    assert find_all(nums, 3) == [1, 3]
    print("all checks passed")


if __name__ == "__main__":
    main()
