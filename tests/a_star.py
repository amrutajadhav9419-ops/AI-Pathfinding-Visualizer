import pytest

from algorithm.a_star import AStarSearch

def test_a_star_finds_shortest_path():
    algorithm = AStarSearch(rows=5, cols=5)

    start = (0, 0)
    goal = (2, 2)

    result = algorithm.search(start, goal)

    assert result["path"]
    assert result["path"][0] == start
    assert result["path"][-1] == goal
    assert result["path_cost"] == 4


def test_a_star_start_equals_goal():
    algorithm = AStarSearch(rows=5, cols=5)

    start = (0, 0)
    result = algorithm.search(start, start)

    assert result["path"] == [start]
    assert result["path_cost"] == 0


def test_a_star_with_obstacles():
    obstacles = {(0, 1), (1, 1)}

    algorithm = AStarSearch(
        rows=5,
        cols=5,
        obstacles=obstacles
    )

    result = algorithm.search((0, 0), (2, 2))

    assert result["path"]
    assert result["path_cost"] == len(result["path"]) - 1
    assert not any(node in obstacles for node in result["path"])


def test_a_star_invalid_start():
    algorithm = AStarSearch(rows=5, cols=5)

    with pytest.raises(ValueError):
        algorithm.search((-1, 0), (2, 2))
