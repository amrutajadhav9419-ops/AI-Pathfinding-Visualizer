
from typing import List, Set

from algorithm.node import Node


class Grid:

    def __init__(
        self,
        rows: int,
        cols: int,
        obstacles: Set[Node] = None
    ):
        if rows <= 0 or cols <= 0:
            raise ValueError("Grid dimensions must be positive.")

        self.rows = rows
        self.cols = cols
        self.obstacles = obstacles or set()

    def is_within_bounds(self, node: Node) -> bool:
        row, col = node
        return 0 <= row < self.rows and 0 <= col < self.cols

    def is_walkable(self, node: Node) -> bool:
        return (
            self.is_within_bounds(node)
            and node not in self.obstacles
        )

