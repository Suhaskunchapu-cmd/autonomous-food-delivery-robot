"""The restaurant as a grid map.

The floor is split into square cells (like squares on graph paper).
Each cell is either free (0) or blocked (1) by a wall, counter, table or chair.
The robot can only drive through free cells.

This is the "pre-mapped layout" from the project: the map is made once,
before the robot starts delivering.
"""
import numpy as np

CELL_SIZE_M = 0.25          # each cell is 25 cm x 25 cm
ROWS, COLS = 24, 32         # 6 m x 8 m restaurant floor

KITCHEN = (2, 3)            # where the robot picks up the food (row, col)

# Each table has an ID, a centre cell and a "serving spot":
# the free cell next to the table where the robot parks.
TABLES = {
    1: {"centre": (8, 12),  "serve": (8, 9)},
    2: {"centre": (17, 9),  "serve": (14, 9)},
    3: {"centre": (12, 24), "serve": (12, 20)},
    4: {"centre": (19, 24), "serve": (16, 24)},
}
TABLE_RADIUS_CELLS = 2      # a table plus its chairs blocks a 5 x 5 block


def build_map():
    """Return the restaurant grid: 0 = free cell, 1 = blocked cell."""
    grid = np.zeros((ROWS, COLS), dtype=int)

    # Outer walls
    grid[0, :] = 1
    grid[-1, :] = 1
    grid[:, 0] = 1
    grid[:, -1] = 1

    # Kitchen counter along the top-left
    grid[1:4, 6:8] = 1

    # Tables (with chairs around them)
    for table in TABLES.values():
        r, c = table["centre"]
        k = TABLE_RADIUS_CELLS
        grid[r - k:r + k + 1, c - k:c + k + 1] = 1

    # A pillar in the middle of the room
    grid[16:19, 16:18] = 1
    return grid


def is_free(grid, cell):
    """True if the cell is inside the map and not blocked."""
    r, c = cell
    return 0 <= r < grid.shape[0] and 0 <= c < grid.shape[1] and grid[r, c] == 0
