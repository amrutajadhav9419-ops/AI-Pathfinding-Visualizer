
from typing import Dict, List, Optional

from algorithms.node import Node


def reconstruct_path(
    came_from: Dict[Node, Optional[Node]],
    start: Node,
    goal: Node
) -> List[Node]:

    if goal != start and goal not in came_from:
        return []

    path = []
    current: Optional[Node] = goal

    while current is not None:
        path.append(current)

        if current == start:
            break

        current = came_from.get(current)

    if not path or path[-1] != start:
        return []

    path.reverse()
    return path
