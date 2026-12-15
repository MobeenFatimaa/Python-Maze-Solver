import random


def generate_maze(rows=15, cols=21, seed=None):
    if seed is not None:
        random.seed(seed)

    # Ensure odd dimensions so walls cleanly surround passages
    rows = rows if rows % 2 == 1 else rows + 1
    cols = cols if cols % 2 == 1 else cols + 1

    grid = [["#" for _ in range(cols)] for _ in range(rows)]

    def carve(r, c):
        grid[r][c] = "."
        directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 1 <= nr < rows - 1 and 1 <= nc < cols - 1 and grid[nr][nc] == "#":
                grid[r + dr // 2][c + dc // 2] = "."
                carve(nr, nc)

    carve(1, 1)
    start = (1, 1)
    goal = (rows - 2, cols - 2)
    grid[start[0]][start[1]] = "S"
    grid[goal[0]][goal[1]] = "E"

    return grid, start, goal
