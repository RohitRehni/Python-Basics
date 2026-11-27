"""
Topic: quick_sort | Concept: sorting | Stage: 04-dsa
Run:   python3 04-dsa/sorting/quick_sort.py

Explore:
* Pick a pivot, partition into smaller / larger, recurse
* O(n log n) average, O(n^2) worst (bad pivots on sorted input)
* Random pivot makes the worst case unlikely
* In-place Lomuto partition: O(log n) stack space, not stable
* Three-way partition handles many duplicates well
"""

import random


def quick_sort_simple(items):
    """Readable version: builds new lists (O(n) extra space)."""
    if len(items) <= 1:
        return list(items)
    pivot = items[len(items) // 2]
    return (quick_sort_simple([x for x in items if x < pivot])
            + [x for x in items if x == pivot]
            + quick_sort_simple([x for x in items if x > pivot]))


def partition(a, lo, hi, rng):
    p = rng.randint(lo, hi)
    a[p], a[hi] = a[hi], a[p]
    pivot = a[hi]
    store = lo
    for i in range(lo, hi):
        if a[i] < pivot:
            a[i], a[store] = a[store], a[i]
            store += 1
    a[store], a[hi] = a[hi], a[store]
    return store


def quick_sort_in_place(a, lo=0, hi=None, rng=random.Random(0)):
    if hi is None:
        hi = len(a) - 1
    while lo < hi:
        p = partition(a, lo, hi, rng)
        # recurse into the smaller side to keep the stack O(log n)
        if p - lo < hi - p:
            quick_sort_in_place(a, lo, p - 1, rng)
            lo = p + 1
        else:
            quick_sort_in_place(a, p + 1, hi, rng)
            hi = p - 1


def main() -> None:
    print("Topic: quick sort")
    data = [10, 80, 30, 90, 40, 50, 70]
    print(f"input:    {data}")
    print(f"simple:   {quick_sort_simple(data)}")
    in_place = list(data)
    quick_sort_in_place(in_place)
    print(f"in place: {in_place}")

    rng = random.Random(3)
    for _ in range(200):
        case = [rng.randint(0, 20) for _ in range(rng.randint(0, 60))]
        b = list(case)
        quick_sort_in_place(b)
        assert quick_sort_simple(case) == b == sorted(case)
    already_sorted = list(range(2000))
    quick_sort_in_place(already_sorted)
    assert already_sorted == list(range(2000))
    print("all checks passed (incl. 2000 already-sorted items with a random pivot)")


if __name__ == "__main__":
    main()
