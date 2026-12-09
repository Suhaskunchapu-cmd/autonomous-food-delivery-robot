"""Quick checks that the planner behaves correctly. Run: python -m pytest"""
from astar import astar
from restaurant_map import KITCHEN, TABLES, build_map, is_free


def test_every_table_is_reachable():
    grid = build_map()
    for tid, t in TABLES.items():
        path, _ = astar(grid, KITCHEN, t["serve"])
        assert path is not None, f"Table {tid} unreachable"
        assert path[0] == KITCHEN and path[-1] == t["serve"]


def test_path_only_uses_free_cells():
    grid = build_map()
    path, _ = astar(grid, KITCHEN, TABLES[3]["serve"])
    assert all(is_free(grid, cell) for cell in path)


def test_straight_line_on_empty_grid():
    import numpy as np
    grid = np.zeros((10, 10), dtype=int)
    path, _ = astar(grid, (0, 0), (0, 9))
    assert len(path) == 10          # 9 straight moves, no detours
