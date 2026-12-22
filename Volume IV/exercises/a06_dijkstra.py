# A06 | Dijkstra shortest path

import heapq


def dijkstra(
    graph: dict[int, list[tuple[int, int | float]]],
    source: int
) -> dict[int, int | float]:

    distances = {}

    for vertex in graph:
        distances[vertex] = float("inf")

    distances[source] = 0

    queue = [(0, source)]

    while queue:
        current_distance, current_vertex = heapq.heappop(queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbour, weight in graph[current_vertex]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance

            heapq.heappush(
                queue,
                (new_distance, neighbour)
            )

    return distances

def main() -> None:
    graph = {
        0: [(1, 4), (2, 1)],
        1: [],
        2: [(1, 2)]
    }

    print(dijkstra(graph, 0))

    graph[3] = []

    print(dijkstra(graph, 0))

if __name__ == "__main__":
    main()
