from heapq import heapify, heappop, heappush
from math import inf


FIGURES = (
    [
        ("A", "D", 4), ("B", "D", 8), ("B", "C", 2),
        ("C", "E", 5), ("C", "J", 10), ("D", "F", 6),
        ("D", "G", 3), ("D", "H", 9), ("D", "K", 6),
        ("E", "H", 4), ("E", "I", 9), ("E", "J", 2),
        ("F", "G", 1), ("F", "K", 7), ("G", "K", 4),
        ("H", "I", 3), ("H", "K", 6), ("I", "J", 7),
        ("J", "L", 1),
    ],
    [
        ("A", "B", 2), ("A", "D", 15), ("A", "I", 9),
        ("B", "C", 3), ("B", "D", 5), ("B", "E", 17),
        ("C", "E", 12), ("C", "F", 18), ("D", "E", 4),
        ("D", "G", 6), ("E", "F", 13), ("E", "G", 11),
        ("E", "H", 7), ("F", "H", 14), ("G", "H", 19),
        ("G", "I", 8), ("G", "J", 1), ("H", "J", 16),
        ("I", "J", 1),
    ],
)


def build_graph(edges):
    graph = {}
    for source, target, weight in edges:
        graph.setdefault(source, {})[target] = weight
        graph.setdefault(target, {})[source] = weight
    return graph


def dijkstra(graph, start):
    distance = dict.fromkeys(graph, inf)
    distance[start] = 0
    parent = {}
    queue = [(0, start)]
    steps = []

    while queue:
        cost, vertex = heappop(queue)

        # Skip entries replaced by a cheaper path.
        if cost != distance[vertex]:
            continue

        updates = []
        for neighbor, weight in sorted(graph[vertex].items()):
            new_cost = cost + weight
            if new_cost < distance[neighbor]:
                distance[neighbor] = new_cost
                parent[neighbor] = vertex
                heappush(queue, (new_cost, neighbor))
                updates.append((neighbor, new_cost))

        steps.append((vertex, cost, updates))

    return distance, parent, steps


def path_to(parent, start, target):
    path = [target]

    while path[-1] != start:
        predecessor = parent.get(path[-1])
        if predecessor is None:
            return []
        path.append(predecessor)

    return path[::-1]


def prim(graph, start):
    visited = {start}
    frontier = [
        (weight, start, neighbor)
        for neighbor, weight in graph[start].items()
    ]
    heapify(frontier)
    tree = []

    while frontier and len(visited) < len(graph):
        cost, source, target = heappop(frontier)
        if target in visited:
            continue

        visited.add(target)
        tree.append((source, target, cost))

        for neighbor, weight in graph[target].items():
            if neighbor not in visited:
                heappush(frontier, (weight, target, neighbor))

    if len(visited) < len(graph):
        raise ValueError("The graph is disconnected.")

    return tree


def main():
    start = "A"

    for number, edges in enumerate(FIGURES, start=1):
        graph = build_graph(edges)
        distance, parent, _ = dijkstra(graph, start)

        print(f"\nFigure {number} shortest paths from {start}")
        for vertex in sorted(graph):
            path = " -> ".join(path_to(parent, start, vertex))
            print(f"{vertex}: {path}, cost {distance[vertex]}")

        if "L" not in graph:
            print("Vertex L is absent from this figure.")

        tree = prim(graph, start)
        tree_edges = ", ".join(f"{u}-{v} ({w})" for u, v, w in tree)
        print("Prim edges:", tree_edges)
        print("Minimum spanning tree cost:", sum(w for _, _, w in tree))


if __name__ == "__main__":
    main()