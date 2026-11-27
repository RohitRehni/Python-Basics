"""
Topic: doubly_linked_list | Concept: linked-lists | Stage: 04-dsa
Run:   python3 04-dsa/linked-lists/doubly_linked_list.py

Explore:
* Nodes link both ways (prev and next): delete a known node in O(1)
* Sentinel head/tail nodes remove all the "is it empty?" special cases
* Used inside LRU caches: move a node to the front in O(1)
* collections.deque is a doubly linked list of blocks
"""

from collections import OrderedDict


class Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key, self.value = key, value
        self.prev = self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head, self.tail = Node(), Node()  # sentinels
        self.head.next, self.tail.prev = self.tail, self.head
        self.size = 0

    def push_front(self, node):
        node.prev, node.next = self.head, self.head.next
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def unlink(self, node):
        node.prev.next, node.next.prev = node.next, node.prev
        self.size -= 1

    def pop_back(self):
        node = self.tail.prev
        if node is self.head:
            return None
        self.unlink(node)
        return node

    def keys(self):
        cur = self.head.next
        while cur is not self.tail:
            yield cur.key
            cur = cur.next


class LRUCache:
    """Least-recently-used cache: dict for lookup + list for recency, all O(1)."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.map = {}
        self.order = DoublyLinkedList()

    def get(self, key):
        node = self.map.get(key)
        if node is None:
            return None
        self.order.unlink(node)
        self.order.push_front(node)
        return node.value

    def put(self, key, value):
        if key in self.map:
            self.order.unlink(self.map.pop(key))
        node = Node(key, value)
        self.map[key] = node
        self.order.push_front(node)
        if self.order.size > self.capacity:
            evicted = self.order.pop_back()
            del self.map[evicted.key]


def main() -> None:
    print("Topic: doubly linked list (as an LRU cache)")
    cache = LRUCache(2)
    reference = OrderedDict()

    def ref_put(k, v):
        reference[k] = v
        reference.move_to_end(k, last=False)
        if len(reference) > 2:
            reference.popitem(last=True)

    def ref_get(k):
        if k in reference:
            reference.move_to_end(k, last=False)
            return reference[k]
        return None

    steps = [("put", "a", 1), ("put", "b", 2), ("get", "a"), ("put", "c", 3),
             ("get", "b"), ("get", "a"), ("get", "c")]
    for step in steps:
        if step[0] == "put":
            cache.put(step[1], step[2])
            ref_put(step[1], step[2])
            print(f"put {step[1]}={step[2]:<3} order (newest first): {list(cache.order.keys())}")
        else:
            got = cache.get(step[1])
            assert got == ref_get(step[1])
            print(f"get {step[1]} -> {got!s:<4} order: {list(cache.order.keys())}")
        assert list(cache.order.keys()) == list(reference.keys())
    print("all checks passed (matches an OrderedDict-based LRU)")


if __name__ == "__main__":
    main()
