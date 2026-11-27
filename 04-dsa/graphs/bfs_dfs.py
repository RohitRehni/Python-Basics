"""
Topic: bfs_dfs | Concept: graphs | Stage: 04-dsa
Run:   python3 04-dsa/graphs/bfs_dfs.py

Explore:
* Adjacency list: dict of node -> list of neighbours; O(V + E) space
* BFS uses a queue and visits by distance: shortest path in unweighted graphs
* DFS uses a stack (or recursion): reachability, cycles, connected components
* Both are O(V + E); always keep a "visited" set
* Grids are graphs too: each cell's neighbours are up/down/left/right
"""

from collections import deque

GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
    "G": ["H"],
    "H": ["G"],
}


def bfs_order(graph, start):
    seen, order, queue = {start}, [], deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return order


def shortest_path(graph, start, goal):
    parent, queue = {start: None}, deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        for nxt in graph[node]:
            if nxt not in parent:
                parent[nxt] = node
                queue.append(nxt)
    return None


def dfs_order(graph, start, seen=None):
    seen = set() if seen is None else seen
    seen.add(start)
    order = [start]
    for nxt in graph[start]:
        if nxt not in seen:
            order += dfs_order(graph, nxt, seen)
    return order


def components(graph):
    seen, result = set(), []
    for node in graph:
        if node not in seen:
            result.append(sorted(dfs_order(graph, node, seen)))
    return result


def count_islands(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#" and (r, c) not in seen:
                islands += 1
                stack = [(r, c)]
                seen.add((r, c))
                while stack:
                    y, x = stack.pop()
                    for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                        if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == "#" \
                                and (ny, nx) not in seen:
                            seen.add((ny, nx))
                            stack.append((ny, nx))
    return islands


def main() -> None:
    print("Topic: BFS and DFS")
    print(f"BFS from A: {bfs_order(GRAPH, 'A')}")
    print(f"DFS from A: {dfs_order(GRAPH, 'A')}")
    print(f"shortest A -> F: {shortest_path(GRAPH, 'A', 'F')}")
    print(f"A -> G reachable? {shortest_path(GRAPH, 'A', 'G') is not None}")
    print(f"connected components: {components(GRAPH)}")
    assert bfs_order(GRAPH, "A") == ["A", "B", "C", "D", "E", "F"]
    assert shortest_path(GRAPH, "A", "F") == ["A", "C", "F"]
    assert components(GRAPH) == [["A", "B", "C", "D", "E", "F"], ["G", "H"]]

    grid = ["##..#",
            "#...#",
            "..#..",
            "....#"]
    print(f"islands in grid: {count_islands(grid)}")
    assert count_islands(grid) == 4
    print("all checks passed")


if __name__ == "__main__":
    main()
