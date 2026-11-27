"""
Topic: topological_sort | Concept: graphs | Stage: 04-dsa
Run:   python3 04-dsa/graphs/topological_sort.py

Explore:
* Orders a directed acyclic graph (DAG) so every edge points forward
* Kahn's algorithm: repeatedly take nodes with no incoming edges (in-degree 0)
* If nodes remain at the end, the graph has a cycle
* Uses: build systems, task scheduling, course prerequisites
* stdlib: graphlib.TopologicalSorter (Python 3.9+)
"""

from collections import deque
from graphlib import CycleError, TopologicalSorter

# task -> tasks it depends on
DEPENDS_ON = {
    "deploy": ["test", "build"],
    "test": ["build"],
    "build": ["fetch", "configure"],
    "configure": ["fetch"],
    "fetch": [],
    "docs": ["configure"],
}


def kahn(depends_on):
    users = {task: [] for task in depends_on}
    indegree = {task: len(deps) for task, deps in depends_on.items()}
    for task, deps in depends_on.items():
        for dep in deps:
            users[dep].append(task)
    ready = deque(sorted(t for t, d in indegree.items() if d == 0))
    order = []
    while ready:
        task = ready.popleft()
        order.append(task)
        for user in sorted(users[task]):
            indegree[user] -= 1
            if indegree[user] == 0:
                ready.append(user)
    if len(order) != len(depends_on):
        raise ValueError(f"cycle among: {sorted(set(depends_on) - set(order))}")
    return order


def is_valid_order(order, depends_on):
    position = {task: i for i, task in enumerate(order)}
    return all(position[dep] < position[task] for task, deps in depends_on.items() for dep in deps)


def main() -> None:
    print("Topic: topological sort")
    order = kahn(DEPENDS_ON)
    print(f"Kahn order:     {order}")
    stdlib = list(TopologicalSorter(DEPENDS_ON).static_order())
    print(f"graphlib order: {stdlib}")
    assert is_valid_order(order, DEPENDS_ON) and is_valid_order(stdlib, DEPENDS_ON)

    cyclic = {"a": ["b"], "b": ["c"], "c": ["a"], "d": []}
    try:
        kahn(cyclic)
    except ValueError as err:
        print(f"cyclic graph -> ValueError: {err}")
    try:
        list(TopologicalSorter(cyclic).static_order())
    except CycleError as err:
        print(f"graphlib also detects it: CycleError {err.args[1]}")
    print("all checks passed")


if __name__ == "__main__":
    main()
