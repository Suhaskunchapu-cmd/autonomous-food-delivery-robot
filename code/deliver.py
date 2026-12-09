"""Plan a delivery from the kitchen to a table and draw it.

Usage:
    python deliver.py            # deliver to Table 3
    python deliver.py 4          # deliver to Table 4
    python deliver.py 3 --person # a person blocks the route: stop and re-plan

The --person option shows what the ultrasonic sensor is for:
if something blocks the path, the robot stops, the blocked cells are
marked on the map, and A* plans a new route around them.
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

from astar import astar, path_length_m
from restaurant_map import CELL_SIZE_M, KITCHEN, TABLES, build_map


def draw(grid, path, explored, table_id, title, filename, blocked=None, old_path=None):
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.imshow(grid, cmap=ListedColormap(["#f4f1ea", "#5b4636"]))
    if explored:
        r, c = zip(*explored)
        ax.scatter(c, r, s=18, marker="s", color="#9ecbff", alpha=0.6, label="Cells A* explored")
    if old_path:
        r, c = zip(*old_path)
        ax.plot(c, r, "--", color="#999999", linewidth=2, label="Original route")
    if blocked:
        r, c = zip(*blocked)
        ax.scatter(c, r, s=60, marker="s", color="#e74c3c", label="Person detected")
    if path:
        r, c = zip(*path)
        ax.plot(c, r, color="#0077ff", linewidth=3, label="Planned route")
    ax.scatter(KITCHEN[1], KITCHEN[0], s=160, marker="*", color="#ff9f1c", zorder=5, label="Kitchen")
    for tid, t in TABLES.items():
        r, c = t["centre"]
        ax.text(c, r, f"T{tid}", ha="center", va="center", color="white", fontsize=11, weight="bold")
    goal = TABLES[table_id]["serve"]
    ax.scatter(goal[1], goal[0], s=140, marker="o", color="#2ecc71", zorder=5, label=f"Stop at Table {table_id}")
    ax.set_title(title)
    ax.set_xticks([]); ax.set_yticks([])
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3, fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(filename, dpi=120)
    plt.close(fig)
    print(f"Saved {filename}")


def main():
    table_id = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 3
    person = "--person" in sys.argv
    if table_id not in TABLES:
        sys.exit(f"No table {table_id}. Tables: {list(TABLES)}")

    grid = build_map()
    goal = TABLES[table_id]["serve"]

    path, explored = astar(grid, KITCHEN, goal)
    if path is None:
        sys.exit("No route to that table.")
    print(f"Table {table_id}: route of {len(path)} cells, "
          f"{path_length_m(path, CELL_SIZE_M):.2f} m, A* explored {len(explored)} cells")

    if not person:
        draw(grid, path, explored, table_id,
             f"A* route: kitchen to Table {table_id} ({path_length_m(path, CELL_SIZE_M):.2f} m)",
             f"route_table_{table_id}.png")
        return

    # A person steps into the route part-way along.
    stop_index = len(path) // 3
    r, c = path[stop_index + 3]
    blocked = [(r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)]
    print(f"Ultrasonic sensor: obstacle ahead at cell {(r, c)}. Robot stops and re-plans.")

    for cell in blocked:                 # mark the person on the map
        grid[cell] = 1
    robot_now = path[stop_index]
    new_path, new_explored = astar(grid, robot_now, goal)
    if new_path is None:
        print("No way around: the robot waits until the path is clear.")
        return
    full = path[:stop_index] + new_path
    print(f"New route: {path_length_m(full, CELL_SIZE_M):.2f} m in total")
    draw(grid, full, new_explored, table_id,
         f"Person in the way: robot stops and A* re-plans to Table {table_id}",
         f"replan_table_{table_id}.png", blocked=blocked, old_path=path)


if __name__ == "__main__":
    main()
