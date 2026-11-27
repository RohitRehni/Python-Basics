"""
Topic: binary_search_tree | Concept: trees | Stage: 04-dsa
Run:   python3 04-dsa/trees/binary_search_tree.py

Explore:
* Left subtree < node < right subtree
* insert / search / delete: O(h) where h is the height
* Balanced: h = O(log n). Sorted inserts make a "linked list": h = O(n)
* Delete with two children: replace with the in-order successor
* In-order traversal returns the keys sorted
"""

import random


class Node:
    def __init__(self, key):
        self.key = key
        self.left = self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        def _insert(node, key):
            if node is None:
                return Node(key)
            if key < node.key:
                node.left = _insert(node.left, key)
            elif key > node.key:
                node.right = _insert(node.right, key)
            return node
        self.root = _insert(self.root, key)

    def contains(self, key):
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def delete(self, key):
        def _delete(node, key):
            if node is None:
                return None
            if key < node.key:
                node.left = _delete(node.left, key)
            elif key > node.key:
                node.right = _delete(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                successor = node.right
                while successor.left is not None:
                    successor = successor.left
                node.key = successor.key
                node.right = _delete(node.right, successor.key)
            return node
        self.root = _delete(self.root, key)

    def in_order(self):
        out = []

        def walk(node):
            if node:
                walk(node.left)
                out.append(node.key)
                walk(node.right)
        walk(self.root)
        return out

    def height(self):
        def h(node):
            return 0 if node is None else 1 + max(h(node.left), h(node.right))
        return h(self.root)


def main() -> None:
    print("Topic: binary search tree")
    tree = BST()
    for k in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(k)
    print(f"in-order: {tree.in_order()}, height = {tree.height()}")
    print(f"contains 60: {tree.contains(60)}, contains 65: {tree.contains(65)}")
    tree.delete(50)  # root with two children
    print(f"after deleting 50: {tree.in_order()}, new root = {tree.root.key}")
    assert tree.in_order() == [20, 30, 40, 60, 70, 80]

    skewed = BST()
    for k in range(1, 8):
        skewed.insert(k)
    print(f"sorted inserts 1..7 -> height {skewed.height()} (a balanced tree would be 3)")

    rng = random.Random(5)
    reference = set()
    t = BST()
    for _ in range(2000):
        k = rng.randint(0, 300)
        if rng.random() < 0.6:
            t.insert(k)
            reference.add(k)
        else:
            t.delete(k)
            reference.discard(k)
    assert t.in_order() == sorted(reference)
    print("all checks passed (2000 random ops match a set)")


if __name__ == "__main__":
    main()
