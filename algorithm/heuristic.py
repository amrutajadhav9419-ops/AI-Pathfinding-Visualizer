
from math import sqrt
from typing import Tuple

Node = Tuple[int, int]


def manhattan_distance(start: Node, goal: Node) -> int:
    """
    Calculate Manhattan distance between two grid nodes.
    Suitable for four-directional movement.
    """
    return (
        abs(start[0] - goal[0])
        + abs(start[1] - goal[1])
    )


def euclidean_distance(start: Node, goal: Node) -> float:
    """
    Calculate Euclidean distance between two grid nodes.
    Measures straight-line distance.
    """
    row_difference = start[0] - goal[0]
    col_difference = start[1] - goal[1]

    return sqrt(
        row_difference ** 2
        + col_difference ** 2
    )
