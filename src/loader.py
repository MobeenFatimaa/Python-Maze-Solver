def load_maze(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        grid = [list(line.strip()) for line in f if line.strip()]

    start = goal = None
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == "S":
                start = (r, c)
            elif val == "E":
                goal = (r, c)

    if start is None or goal is None:
        raise ValueError("Maze must contain both 'S' (start) and 'E' (end).")

    return grid, start, goal


def print_maze(grid, path=None):
    display = [row[:] for row in grid]
    if path:
        for r, c in path:
            if display[r][c] not in ("S", "E"):
                display[r][c] = "*"
    for row in display:
        print("".join(row))
