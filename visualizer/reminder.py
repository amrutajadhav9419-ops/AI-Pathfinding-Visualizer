
from typing import Set

from algorithm.node import Node


class Renderer:

    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols

    def render(
        self,
        start: Node,
        goal: Node,
        obstacles: Set[Node],
        path: Set[Node] = None,
        visited: Set[Node] = None
    ) -> str:

        path = path or set()
        visited = visited or set()

        symbols = []

        for row in range(self.rows):
            current_row = []

            for col in range(self.cols):
                node = (row, col)

                if node == start:
                    symbol = "S"
                elif node == goal:
                    symbol = "G"
                elif node in obstacles:
                    symbol = "#"
                elif node in path:
                    symbol = "*"
                elif node in visited:
                    symbol = "."
                else:
                    symbol = "-"

                current_row.append(symbol)

            symbols.append(" ".join(current_row))

        return "\n".join(symbols)
