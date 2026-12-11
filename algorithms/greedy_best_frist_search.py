
import heapq
from typing import Dict, List, Tuple

Node = Tuple[int, int]


def manhattan_distance(start: Node, goal: Node) -> int:
    """
    Calculate Manhattan distance between two nodes.
    """
    return (
        abs(start[0] - goal[0])
        + abs(start[1] - goal[1])
    )


def greedy_best_first_search(
    graph: Dict[Node, List[Node]],
    start: Node,
    goal: Node
) -> List[Node]:
    """
    Find a path using Greedy Best-First Search.
    """

    priority_queue = []
    heapq.heappush(
        priority_queue,
        (manhattan_distance(start, goal), start)
    )

    visited = set()
    came_from = {}

    while priority_queue:
        _, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            return path[::-1]

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                came_from[neighbor] = current

                priority = manhattan_distance(
                    neighbor, goal
                )

                heapq.heappush(
                    priority_queue,
                    (priority, neighbor)
                )

    return []


if __name__ == "__main__":

    graph = {
        (0, 0): [(0, 1), (1, 0)],
        (0, 1): [(0, 0), (0, 2)],
        (1, 0): [(0, 0), (2, 0)],
        (0, 2): [(0, 1), (1, 2)],
        (2, 0): [(1, 0), (2, 1)],
        (1, 2): [(0, 2), (2, 2)],
        (2, 1): [(2, 0), (2, 2)],
        (2, 2): [(1, 2), (2, 1)]
    }

    start = (0, 0)
    goal = (2, 2)

    path = greedy_best_first_search(
        graph, start, goal
    )

    if path:
        print("Path found:")
        print(path)
    else:
        print("No path found.")
