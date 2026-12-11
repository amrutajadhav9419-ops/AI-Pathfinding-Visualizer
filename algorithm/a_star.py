
from typing import Dict, Optional

from algorithm.base_search import BaseSearch
from algorithm.heuristic import manhattan_distance
from algorithm.node import Node
from algorithm.path_reconstruction import reconstruct_path
from algorithm.priority_queue import PriorityQueue


class AStarSearch(BaseSearch):

    def search(self, start: Node, goal: Node) -> Dict:
        if not self.is_valid(start) or not self.is_valid(goal):
            raise ValueError("Start or goal is invalid.")

        frontier = PriorityQueue()
        frontier.push(
    manhattan_distance(start, goal),
    start
)

        came_from: Dict[Node, Optional[Node]] = {start: None}
        cost_so_far: Dict[Node, int] = {start: 0}
        visited = set()

        while not frontier.is_empty():
            current = frontier.pop()

            if current in visited:
                continue

            visited.add(current)

            if current == goal:
                path = reconstruct_path(came_from, start, goal)

                return {
                    "path": path,
                    "visited": visited,
                    "path_cost": cost_so_far[goal]
                }

            for neighbor in self.get_neighbors(current):
                new_cost = cost_so_far[current] + 1

                if (
                    neighbor not in cost_so_far
                    or new_cost < cost_so_far[neighbor]
                ):
                    cost_so_far[neighbor] = new_cost
                    came_from[neighbor] = current

                    priority = (
                        new_cost
                        + manhattan_distance(neighbor, goal)
                    )

                    frontier.push(priority, neighbor)

        return {
            "path": [],
            "visited": visited,
            "path_cost": None
        }
