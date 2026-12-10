
import heapq
from typing import Dict, List, Optional, Set, Tuple

Node = Tuple[int, int]


class GreedyBestFirstSearch:
    """Greedy Best-First Search using Manhattan distance."""

    def __init__(
        self,
        rows: int,
        cols: int,
        obstacles: Optional[Set[Node]] = None
    ):
        if rows <= 0 or cols <= 0:
            raise ValueError("Grid dimensions must be positive.")

        self.rows = rows
        self.cols = cols
        self.obstacles = obstacles or set()

    def heuristic(self, node: Node, goal: Node) -> int:
        """Calculate Manhattan distance."""
        return abs(node[0] - goal[0]) + abs(node[1] - goal[1])

    def get_neighbors(self, node: Node) -> List[Node]:
        row, col = node

        moves = [
            (row - 1, col),
            (row + 1, col),
            (row, col - 1),
            (row, col + 1)
        ]

        return [
            (r, c) for r, c in moves
            if 0 <= r < self.rows
            and 0 <= c < self.cols
            and (r, c) not in self.obstacles
        ]

    def search(self, start: Node, goal: Node) -> Dict:
        if not self.is_valid(start) or not self.is_valid(goal):
            raise ValueError("Start or goal is invalid.")

        frontier = [(self.heuristic(start, goal), start)]
        came_from = {}
        visited = set()

        while frontier:
            _, current = heapq.heappop(frontier)

            if current in visited:
                continue

            visited.add(current)

            if current == goal:
                path = [goal]

                while current in came_from:
                    current = came_from[current]
                    path.append(current)

                path.reverse()

                return {
                    "path": path,
                    "visited": visited,
                    "path_cost": len(path) - 1
                }

            for neighbor in self.get_neighbors(current):
                if neighbor not in visited:
                    if neighbor not in came_from:
                        came_from[neighbor] = current

                    priority = self.heuristic(neighbor, goal)
                    heapq.heappush(frontier, (priority, neighbor))

        return {
            "path": [],
            "visited": visited,
            "path_cost": None
        }

    def is_valid(self, node: Node) -> bool:
        row, col = node

        return (
            0 <= row < self.rows
            and 0 <= col < self.cols
            and node not in self.obstacles
      )
      
