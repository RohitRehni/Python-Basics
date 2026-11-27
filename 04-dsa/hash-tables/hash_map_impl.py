"""
Topic: hash_map_impl | Concept: hash-tables | Stage: 04-dsa
Run:   python3 04-dsa/hash-tables/hash_map_impl.py

Explore:
* hash(key) % capacity picks a bucket; average O(1) get/put/delete
* Collisions: separate chaining (a list per bucket) vs open addressing
* Load factor = items / buckets; resize (double + rehash) above ~0.75
* Resizing costs O(n) but is rare: amortised O(1) per insert
* Keys must be hashable and must not change while stored
"""

import random


class HashMap:
    def __init__(self, capacity=4, max_load=0.75):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0
        self._max_load = max_load
        self.resizes = 0

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > self._max_load:
            self._resize()

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            if k == key:
                return v
        return default

    def delete(self, key):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def _resize(self):
        old = self._buckets
        self._buckets = [[] for _ in range(len(old) * 2)]
        self.resizes += 1
        for bucket in old:
            for k, v in bucket:
                self._bucket(k).append((k, v))

    def __len__(self):
        return self._size

    def stats(self):
        lengths = [len(b) for b in self._buckets]
        return f"{self._size} items, {len(lengths)} buckets, longest chain {max(lengths)}"


def main() -> None:
    print("Topic: hash map (separate chaining)")
    m = HashMap()
    for word in ["apple", "banana", "cherry"]:
        m.put(word, len(word))
    m.put("apple", 99)
    print(f"apple = {m.get('apple')}, missing = {m.get('kiwi', 'n/a')}, len = {len(m)}")
    assert m.get("apple") == 99 and len(m) == 3

    rng = random.Random(1)
    reference = {}
    for _ in range(5000):
        k = rng.randint(0, 999)
        if rng.random() < 0.7:
            v = rng.random()
            m.put(k, v)
            reference[k] = v
        else:
            assert m.delete(k) == (k in reference)
            reference.pop(k, None)
    for k in range(1000):
        assert m.get(k) == reference.get(k)
    print(f"after 5000 random ops: {m.stats()}, resized {m.resizes} times")
    print("all checks passed (matches dict)")


if __name__ == "__main__":
    main()
