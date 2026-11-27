"""
Topic: simple_sorts | Concept: sorting | Stage: 04-dsa
Run:   python3 04-dsa/sorting/simple_sorts.py

Explore:
* Bubble sort: swap neighbours; O(n^2), O(n) best case with early exit
* Selection sort: pick the minimum each pass; O(n^2) always, few swaps
* Insertion sort: grow a sorted prefix; O(n^2) worst, O(n) on nearly sorted data
* All three sort in place: O(1) extra space
* Stability: bubble and insertion keep equal items in order; selection does not
"""

import random


def bubble_sort(items):
    a = list(items)
    n = len(a)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break
    return a


def selection_sort(items):
    a = list(items)
    for i in range(len(a)):
        smallest = min(range(i, len(a)), key=a.__getitem__)
        a[i], a[smallest] = a[smallest], a[i]
    return a


def insertion_sort(items):
    a = list(items)
    for i in range(1, len(a)):
        current = a[i]
        j = i - 1
        while j >= 0 and a[j] > current:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = current
    return a


def main() -> None:
    print("Topic: simple sorts")
    rng = random.Random(42)
    data = [rng.randint(0, 99) for _ in range(10)]
    print(f"input:     {data}")
    for sort in (bubble_sort, selection_sort, insertion_sort):
        result = sort(data)
        assert result == sorted(data)
        print(f"{sort.__name__:<15}{result}")
    for _ in range(200):
        case = [rng.randint(-50, 50) for _ in range(rng.randint(0, 30))]
        assert bubble_sort(case) == selection_sort(case) == insertion_sort(case) == sorted(case)
    print("all checks passed (200 random lists match sorted())")


if __name__ == "__main__":
    main()
