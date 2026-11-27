"""
Topic: dijkstra | Concept: graphs | Stage: 04-dsa
Run:   python3 04-dsa/graphs/dijkstra.py

Explore:
* Shortest paths from one source in a graph with non-negative weights
* Always expand the closest unfinished node: a min-heap of (distance, node)
* O((V + E) log V) with a binary heap
* Skip stale heap entries instead of a decrease-key operation
* Negative weights break it: use Bellman-Ford instead
"""

import heapq
import itertools

ROADS = {
    "home": {"cafe": 4, "park": 1},
    "park": {"cafe": 2, "office": 7},
    "cafe": {"office": 3, "gym": 6},
    "office": {"gym": 1},
    "gym": {},
}


def dijkstra(graph, source):
    dist = {source: 0}
    prev = {}
    heap = [(0, source)]
    done = set()
    while heap:
        d, node = heapq.heappop(heap)
        if node in done:
            continue  # stale entry
        done.add(node)
        for nxt, weight in graph[node].items():
            nd = d + weight
            if nd < dist.get(nxt, float("inf")):
                dist[nxt] = nd
                prev[nxt] = node
                heapq.heappush(heap, (nd, nxt))
    return dist, prev


def path_to(prev, target):
    path = [target]
    while path[-1] in prev:
        path.append(prev[path[-1]])
    return path[::-1]


def brute_force(graph, source, target):
    """Try every simple path: exponential, only to check the answer."""
    nodes = [n for n in graph if n not in (source, target)]
    best = float("inf")
    for r in range(len(nodes) + 1):
        for middle in itertools.permutations(nodes, r):
            route = [source, *middle, target]
            if all(b in graph[a] for a, b in zip(route, route[1:])):
                best = min(best, sum(graph[a][b] for a, b in zip(route, route[1:])))
    return best


def main() -> None:
    print("Topic: Dijkstra's shortest paths")
    dist, prev = dijkstra(ROADS, "home")
    for place in ROADS:
        print(f"home -> {place:<7} {dist[place]:>2}  via {' -> '.join(path_to(prev, place))}")
        assert dist[place] == (0 if place == "home" else brute_force(ROADS, "home", place))
    print("all checks passed (matches brute force)")


if __name__ == "__main__":
    main()
