
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Set, Tuple

Node = Tuple[int, int]


class BaseSearch(ABC):
    """Base class for grid-based pathfinding algorithms."""

    def __init__(
        self,
        rows: int,
        cols: int,
        obstacles: Optional[Set[Node]] = None
    ) -> None:
        if rows <= 0 or cols <= 0:
            raise ValueError("Grid dimensions must be positive.")

        self.rows = rows
        self.cols = cols
        self.obstacles = set(obstacles) if obstacles is not None else set()

        for obstacle in self.obstacles:
            if not self.is_within_bounds(obstacle):
                raise ValueError(
                    f"Obstacle position {obstacle} is outside the grid."
                )

    def is_within_bounds(self, node: Node) -> bool:
        """Check whether a node is inside the grid."""
        row, col = node

        return (
            0 <= row < self.rows
            and 0 <= col < self.cols
        )

    def is_valid(self, node: Node) -> bool:
        """Check whether a node is inside the grid and not blocked."""
        return (
            self.is_within_bounds(node)
            and node not in self.obstacles
        )

    def get_neighbors(self, node: Node) -> List[Node]:
        """Return valid four-directional neighboring nodes."""
        if not self.is_valid(node):
            raise ValueError(f"Invalid node: {node}")

        row, col = node

        moves = [
            (row - 1, col),
            (row + 1, col),
            (row, col - 1),
            (row, col + 1)
        ]

        return [
            neighbor
            for neighbor in moves
            if self.is_valid(neighbor)
        ]

    @abstractmethod
    def search(self, start: Node, goal: Node) -> Dict:
        """Execute the search algorithm."""
        raise NotImplementedError
