"""
Topic: queue_deque | Concept: stacks-queues | Stage: 04-dsa
Run:   python3 04-dsa/stacks-queues/queue_deque.py

Explore:
* Queue = first in, first out
* list.pop(0) is O(n): every item shifts left. Avoid it for queues
* Circular buffer queue: fixed array + head index, O(1) enqueue/dequeue
* collections.deque: O(1) at both ends, maxlen for a bounded window
* Two stacks make a queue with amortised O(1) operations
"""

from collections import deque


class CircularQueue:
    def __init__(self, capacity):
        self._data = [None] * capacity
        self._head = 0
        self._size = 0

    def enqueue(self, item):
        if self._size == len(self._data):
            raise OverflowError("queue is full")
        self._data[(self._head + self._size) % len(self._data)] = item
        self._size += 1

    def dequeue(self):
        if self._size == 0:
            raise IndexError("queue is empty")
        item = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % len(self._data)
        self._size -= 1
        return item

    def __len__(self):
        return self._size


class TwoStackQueue:
    def __init__(self):
        self._in, self._out = [], []

    def enqueue(self, item):
        self._in.append(item)

    def dequeue(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        return self._out.pop()


def main() -> None:
    print("Topic: queues and deques")
    cq = CircularQueue(3)
    for x in (1, 2, 3):
        cq.enqueue(x)
    try:
        cq.enqueue(4)
    except OverflowError as err:
        print(f"enqueue 4 -> OverflowError: {err}")
    out = [cq.dequeue(), cq.dequeue()]
    cq.enqueue(4)
    cq.enqueue(5)  # wraps around the end of the array
    out += [cq.dequeue() for _ in range(len(cq))]
    print(f"circular queue order: {out}")
    assert out == [1, 2, 3, 4, 5]

    tsq = TwoStackQueue()
    for x in "abc":
        tsq.enqueue(x)
    first = tsq.dequeue()
    tsq.enqueue("d")
    rest = [tsq.dequeue() for _ in range(3)]
    print(f"two-stack queue order: {[first] + rest}")
    assert [first] + rest == list("abcd")

    d = deque([2, 3])
    d.appendleft(1)
    d.append(4)
    print(f"deque: {list(d)}, popleft = {d.popleft()}, pop = {d.pop()}")
    window = deque(maxlen=3)
    for reading in [10, 20, 30, 40, 50]:
        window.append(reading)
    print(f"last 3 readings (maxlen=3): {list(window)}")
    assert list(window) == [30, 40, 50]
    print("all checks passed")


if __name__ == "__main__":
    main()
