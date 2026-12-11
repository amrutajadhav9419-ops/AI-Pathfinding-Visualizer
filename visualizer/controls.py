
from typing import Set

from algorithm.node import Node
from visualizer.grid import Grid


class Controls:

    def __init__(self, grid: Grid):
        self.grid = grid

    def set_start(self, node: Node) -> Node:
        if not self.grid.is_walkable(node):
            raise ValueError("Start node is invalid.")
        return node

    def set_goal(self, node: Node) -> Node:
        if not self.grid.is_walkable(node):
            raise ValueError("Goal node is invalid.")
        return node

    def set_obstacles(self, obstacles: Set[Node]) -> Set[Node]:
        for node in obstacles:
            if not self.grid.is_within_bounds(node):
                raise ValueError(
                    f"Obstacle node {node} is outside the grid."
                )

        self.grid.obstacles = set(obstacles)
        return self.grid.obstacles
