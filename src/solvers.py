from collections import deque
import heapq


def get_neighbors(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            yield (nr, nc)


def reconstruct_path(parent, goal):
    if goal not in parent:
        return []
    path = []
    curr = goal
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path


def solve_bfs(grid, start, goal):
    queue = deque([start])
    parent = {start: None}
    visited_order = []

    while queue:
        curr = queue.popleft()
        visited_order.append(curr)
        if curr == goal:
            break

        for nxt in get_neighbors(grid, *curr):
            if nxt not in parent:
                parent[nxt] = curr
                queue.append(nxt)

    return reconstruct_path(parent, goal), visited_order


def solve_dfs(grid, start, goal):
    stack = [start]
    parent = {start: None}
    visited_order = []

    while stack:
        curr = stack.pop()
        visited_order.append(curr)
        if curr == goal:
            break

        for nxt in get_neighbors(grid, *curr):
            if nxt not in parent:
                parent[nxt] = curr
                stack.append(nxt)

    return reconstruct_path(parent, goal), visited_order


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def solve_astar(grid, start, goal):
    open_heap = [(manhattan(start, goal), 0, start)]
    parent = {start: None}
    g_score = {start: 0}
    visited_order = []

    while open_heap:
        _, current_g, curr = heapq.heappop(open_heap)
        if curr in visited_order:
            continue
        visited_order.append(curr)

        if curr == goal:
            break

        for nxt in get_neighbors(grid, *curr):
            tentative_g = current_g + 1
            if tentative_g < g_score.get(nxt, float("inf")):
                g_score[nxt] = tentative_g
                parent[nxt] = curr
                f_score = tentative_g + manhattan(nxt, goal)
                heapq.heappush(open_heap, (f_score, tentative_g, nxt))

    return reconstruct_path(parent, goal), visited_order
