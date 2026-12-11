
import networkx as nx

from visualizer.grid import Grid
from algorithm.node import Node


class GraphBuilder:

    @staticmethod
    def build(grid: Grid) -> nx.Graph:
        graph = nx.Graph()

        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]

        for row in range(grid.rows):
            for col in range(grid.cols):
                node: Node = (row, col)

                if not grid.is_walkable(node):
                    continue

                graph.add_node(node)

                for dr, dc in directions:
                    neighbor = (row + dr, col + dc)

                    if grid.is_walkable(neighbor):
                        graph.add_edge(node, neighbor, weight=1)

        return graph

    @staticmethod
    def get_positions(graph: nx.Graph) -> dict:
        return {
            node: (node[1], -node[0])
            for node in graph.nodes
        }
