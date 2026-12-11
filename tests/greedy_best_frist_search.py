
import pytest

from algorithm.greedy_best_first_search import GreedyBestFirstSearch


def test_greedy_finds_path():
    algorithm = GreedyBestFirstSearch(rows=5, cols=5)

    start = (0, 0)
    goal = (2, 2)

    result = algorithm.search(start, goal)

    assert result["path"]
    assert result["path"][0] == start
    assert result["path"][-1] == goal
    assert result["path_cost"] == len(result["path"]) - 1


def test_greedy_start_equals_goal():
    algorithm = GreedyBestFirstSearch(rows=5, cols=5)

    start = (0, 0)

    result = algorithm.search(start, start)

    assert result["path"] == [start]
    assert result["path_cost"] == 0


def test_greedy_with_obstacles():
    obstacles = {(0, 1), (1, 1)}

    algorithm = GreedyBestFirstSearch(
        rows=5,
        cols=5,
        obstacles=obstacles
    )

    result = algorithm.search((0, 0), (2, 2))

    assert result["path"]
    assert (0, 1) not in result["path"]
    assert (1, 1) not in result["path"]


def test_greedy_invalid_start():
    algorithm = GreedyBestFirstSearch(rows=5, cols=5)

    with pytest.raises(ValueError):
        algorithm.search((-1, 0), (2, 2))
