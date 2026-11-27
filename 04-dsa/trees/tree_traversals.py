"""
Topic: tree_traversals | Concept: trees | Stage: 04-dsa
Run:   python3 04-dsa/trees/tree_traversals.py

Explore:
* Depth-first: pre-order (node, left, right), in-order, post-order
* Breadth-first (level order) uses a queue
* Recursive versions use O(h) call stack; iterative versions use an explicit stack
* Post-order is how you delete a tree or evaluate an expression tree
"""

from collections import deque


class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right


def pre_order(node):
    return [node.value] + pre_order(node.left) + pre_order(node.right) if node else []


def in_order(node):
    return in_order(node.left) + [node.value] + in_order(node.right) if node else []


def post_order(node):
    return post_order(node.left) + post_order(node.right) + [node.value] if node else []


def in_order_iterative(root):
    out, stack, node = [], [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.value)
        node = node.right
    return out


def level_order(root):
    levels, queue = [], deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            queue.extend(child for child in (node.left, node.right) if child)
        levels.append(level)
    return levels


def evaluate(node):
    """Post-order evaluation of an expression tree."""
    if node.left is None and node.right is None:
        return node.value
    a, b = evaluate(node.left), evaluate(node.right)
    return {"+": a + b, "-": a - b, "*": a * b}[node.value]


def main() -> None:
    print("Topic: tree traversals")
    #        F
    #      /   \
    #     B     G
    #    / \     \
    #   A   D     I
    #      / \   /
    #     C   E H
    root = Node("F", Node("B", Node("A"), Node("D", Node("C"), Node("E"))),
                Node("G", None, Node("I", Node("H"))))
    print(f"pre-order:  {''.join(pre_order(root))}")
    print(f"in-order:   {''.join(in_order(root))}")
    print(f"post-order: {''.join(post_order(root))}")
    print(f"level:      {level_order(root)}")
    assert "".join(pre_order(root)) == "FBADCEGIH"
    assert "".join(in_order(root)) == "ABCDEFGHI" == "".join(in_order_iterative(root))
    assert "".join(post_order(root)) == "ACEDBHIGF"

    expr = Node("*", Node("+", Node(3), Node(4)), Node("-", Node(10), Node(8)))
    print(f"(3 + 4) * (10 - 8) = {evaluate(expr)}")
    assert evaluate(expr) == 14
    print("all checks passed")


if __name__ == "__main__":
    main()
