"""
Topic: min_heap | Concept: heaps | Stage: 04-dsa
Run:   python3 04-dsa/heaps/min_heap.py

Explore:
* A complete binary tree stored in a list: children of i are 2i+1 and 2i+2
* Heap property: every parent <= its children, so the minimum is at index 0
* push / pop: O(log n) (sift up / sift down); peek: O(1)
* heapify a list in O(n)
* Top-k largest with a size-k min-heap: O(n log k)
* stdlib: heapq works on plain lists
"""

import heapq
import random


class MinHeap:
    def __init__(self, items=()):
        self._a = list(items)
        for i in reversed(range(len(self._a) // 2)):
            self._sift_down(i)

    def push(self, item):
        self._a.append(item)
        self._sift_up(len(self._a) - 1)

    def pop(self):
        a = self._a
        a[0], a[-1] = a[-1], a[0]
        smallest = a.pop()
        if a:
            self._sift_down(0)
        return smallest

    def peek(self):
        return self._a[0]

    def __len__(self):
        return len(self._a)

    def _sift_up(self, i):
        a = self._a
        while i > 0:
            parent = (i - 1) // 2
            if a[i] >= a[parent]:
                break
            a[i], a[parent] = a[parent], a[i]
            i = parent

    def _sift_down(self, i):
        a, n = self._a, len(self._a)
        while True:
            smallest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < n and a[child] < a[smallest]:
                    smallest = child
            if smallest == i:
                return
            a[i], a[smallest] = a[smallest], a[i]
            i = smallest


def top_k(nums, k):
    heap = []
    for n in nums:
        if len(heap) < k:
            heapq.heappush(heap, n)
        elif n > heap[0]:
            heapq.heapreplace(heap, n)
    return sorted(heap, reverse=True)


def main() -> None:
    print("Topic: min-heap / priority queue")
    h = MinHeap([5, 3, 8, 1])
    h.push(0)
    print(f"peek = {h.peek()}, pop order = {[h.pop() for _ in range(len(h))]}")

    tasks = MinHeap()
    for priority, name in [(3, "write docs"), (1, "fix prod bug"), (2, "review PR")]:
        tasks.push((priority, name))
    print(f"tasks by priority: {[tasks.pop()[1] for _ in range(len(tasks))]}")

    rng = random.Random(9)
    nums = [rng.randint(0, 10_000) for _ in range(1000)]
    mine = MinHeap(nums)
    assert [mine.pop() for _ in range(len(nums))] == sorted(nums)
    assert top_k(nums, 5) == heapq.nlargest(5, nums)
    print(f"top 5 of 1000 numbers: {top_k(nums, 5)}")
    print("all checks passed (matches sorted() and heapq.nlargest)")


if __name__ == "__main__":
    main()
