"""A* path planning on the restaurant grid.

A* finds the shortest route from the kitchen to a table.
It always explores the cell with the lowest score

    f(n) = g(n) + h(n)

    g(n) = real distance driven so far, from the start to cell n
    h(n) = estimated distance left, from cell n to the goal (the "heuristic")

Because h points towards the goal, A* checks far fewer cells than
searching blindly in every direction, but still finds the shortest path.
"""
import heapq
import math

from restaurant_map import is_free

# The robot can move to 8 neighbouring cells: 4 straight and 4 diagonal.
# Straight moves cost 1 cell; diagonal moves cost sqrt(2) = 1.414 cells.
MOVES = [(-1, 0, 1.0), (1, 0, 1.0), (0, -1, 1.0), (0, 1, 1.0),
         (-1, -1, math.sqrt(2)), (-1, 1, math.sqrt(2)),
         (1, -1, math.sqrt(2)), (1, 1, math.sqrt(2))]


def heuristic(cell, goal):
    """Straight-line (Euclidean) distance to the goal.

    It never overestimates the real distance, so A* still returns
    the shortest path.
    """
    return math.hypot(cell[0] - goal[0], cell[1] - goal[1])


def neighbours(grid, cell):
    """Free cells the robot can move to from this cell."""
    r, c = cell
    for dr, dc, cost in MOVES:
        nxt = (r + dr, c + dc)
        if not is_free(grid, nxt):
            continue
        # Don't cut corners: a diagonal move needs both side cells free,
        # otherwise the robot would clip a table edge.
        if dr != 0 and dc != 0:
            if not (is_free(grid, (r + dr, c)) and is_free(grid, (r, c + dc))):
                continue
        yield nxt, cost


def astar(grid, start, goal):
    """Return (path, cells_explored). path is a list of cells, or None."""
    open_list = [(heuristic(start, goal), start)]   # priority queue sorted by f
    g = {start: 0.0}                                  # best known g for each cell
    came_from = {}                                    # to rebuild the path
    explored = set()

    while open_list:
        _, cell = heapq.heappop(open_list)            # cell with the lowest f
        if cell in explored:
            continue
        explored.add(cell)

        if cell == goal:                              # reached the table
            path = [cell]
            while cell in came_from:
                cell = came_from[cell]
                path.append(cell)
            return path[::-1], explored

        for nxt, step_cost in neighbours(grid, cell):
            new_g = g[cell] + step_cost
            if nxt not in g or new_g < g[nxt]:        # found a shorter way to nxt
                g[nxt] = new_g
                came_from[nxt] = cell
                f = new_g + heuristic(nxt, goal)
                heapq.heappush(open_list, (f, nxt))

    return None, explored                              # no route exists


def path_length_m(path, cell_size_m):
    """Length of a path in metres."""
    total = 0.0
    for a, b in zip(path, path[1:]):
        total += math.hypot(a[0] - b[0], a[1] - b[1])
    return total * cell_size_m
