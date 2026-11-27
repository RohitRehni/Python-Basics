"""
Topic: merge_sort | Concept: sorting | Stage: 04-dsa
Run:   python3 04-dsa/sorting/merge_sort.py

Explore:
* Divide and conquer: split in half, sort each half, merge
* O(n log n) time in every case; O(n) extra space for merging
* Stable: equal keys keep their order (use <= when merging)
* Bottom-up version avoids recursion
* Python's sorted() is Timsort, a merge/insertion hybrid
"""

import random


def merge(left, right, key=lambda x: x):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):  # <= keeps equal items in order: stable
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def merge_sort(items, key=lambda x: x):
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    return merge(merge_sort(items[:mid], key), merge_sort(items[mid:], key), key)


def merge_sort_bottom_up(items):
    runs = [[x] for x in items]
    while len(runs) > 1:
        runs = [merge(runs[i], runs[i + 1]) if i + 1 < len(runs) else runs[i]
                for i in range(0, len(runs), 2)]
    return runs[0] if runs else []


def main() -> None:
    print("Topic: merge sort")
    data = [38, 27, 43, 3, 9, 82, 10]
    print(f"input:      {data}")
    print(f"merge_sort: {merge_sort(data)}")
    print(f"bottom-up:  {merge_sort_bottom_up(data)}")

    people = [("ann", 30), ("bob", 25), ("cid", 30), ("dee", 25)]
    by_age = merge_sort(people, key=lambda p: p[1])
    print(f"stable by age: {by_age}")  # bob before dee, ann before cid
    assert by_age == sorted(people, key=lambda p: p[1])

    rng = random.Random(7)
    for _ in range(200):
        case = [rng.randint(-100, 100) for _ in range(rng.randint(0, 50))]
        assert merge_sort(case) == merge_sort_bottom_up(case) == sorted(case)
    print("all checks passed (200 random lists match sorted())")


if __name__ == "__main__":
    main()
