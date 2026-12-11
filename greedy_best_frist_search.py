
from typing import Dict, Set

from algorithm.base_search import BaseSearch
from algorithm.heuristic import manhattan_distance
from algorithm.node import Node
from algorithm.path_reconstruction import reconstruct_path
from algorithm.priority_queue import PriorityQueue


class GreedyBestFirstSearch(BaseSearch):

    def search(self, start: Node, goal: Node) -> Dict:
        if not self.is_valid(start) or not self.is_valid(goal):
            raise ValueError("Start or goal is invalid.")

        frontier = PriorityQueue()
        frontier.push(manhattan_distance(start, goal), start)

        came_from = {start: None}
        visited: Set[Node] = set()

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
                    "path_cost": len(path) - 1
                }

            for neighbor in self.get_neighbors(current):
                if neighbor not in visited and neighbor not in came_from:
                    came_from[neighbor] = current

                    priority = manhattan_distance(neighbor, goal)
                    frontier.push(priority, neighbor)

        return {
            "path": [],
            "visited": visited,
            "path_cost": None
        }
