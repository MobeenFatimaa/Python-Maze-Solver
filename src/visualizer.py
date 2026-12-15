import math
import pygame

COLORS = {
    "WALL": (28, 32, 40),
    "OPEN": (242, 245, 249),
    "FOG": (15, 18, 24),
    "START": (46, 204, 113),
    "GOAL": (231, 76, 60),
    "VISITED": (116, 185, 255),
    "PATH": (253, 203, 110),
    "HUD_BG": (20, 24, 30),
    "TEXT": (236, 240, 241),
    "MUTED": (149, 165, 166),
}


def _find_endpoints(grid):
    start = goal = None
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == "S":
                start = (r, c)
            elif val == "E":
                goal = (r, c)
    return start, goal


def _is_visible_in_fog(r, c, visited_set, fog_radius=2):
    if (r, c) in visited_set:
        return True
    for vr, vc in visited_set:
        if math.hypot(r - vr, c - vc) <= fog_radius:
            return True
    return False


def run_interactive_maze(
    initial_grid,
    solvers,
    generate_fn,
    default_algo="A*",
    cell_size=26,
    fps=90,
):
    pygame.init()
    pygame.font.init()

    grid = [row[:] for row in initial_grid]
    rows, cols = len(grid), len(grid[0])
    hud_height = 68

    screen = pygame.display.set_mode((cols * cell_size, rows * cell_size + hud_height))
    pygame.display.set_caption("Interactive Python Maze Solver")
    clock = pygame.time.Clock()
    font_main = pygame.font.SysFont("segoeui", 16, bold=True)
    font_sub = pygame.font.SysFont("segoeui", 13)

    algo_names = list(solvers.keys())
    current_algo = default_algo if default_algo in solvers else algo_names[0]

    visited_order = []
    path = []
    visited_set = set()
    path_set = set()
    visit_idx = 0
    path_idx = 0

    state = "READY"  # READY | ANIMATING | DONE | NO_PATH
    fog_of_war = False
    draw_mode = None  # "WALL" or "ERASE"
    move_endpoint = None  # "S" or "E"

    def reset_search():
        nonlocal visited_order, path, visited_set, path_set, visit_idx, path_idx, state
        visited_order = []
        path = []
        visited_set = set()
        path_set = set()
        visit_idx = 0
        path_idx = 0
        state = "READY"

    def trigger_solve():
        nonlocal visited_order, path, visited_set, path_set, visit_idx, path_idx, state
        reset_search()
        start, goal = _find_endpoints(grid)
        if not start or not goal:
            state = "NO_PATH"
            return
        path, visited_order = solvers[current_algo](grid, start, goal)
        visit_idx = 0
        path_idx = 0
        state = "ANIMATING"

    def cell_from_mouse(pos):
        mx, my = pos
        if my < hud_height:
            return None
        r = (my - hud_height) // cell_size
        c = mx // cell_size
        if 0 <= r < rows and 0 <= c < cols:
            return r, c
        return None

    trigger_solve()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1 and len(algo_names) >= 1:
                    current_algo = algo_names[0]
                    trigger_solve()
                elif event.key == pygame.K_2 and len(algo_names) >= 2:
                    current_algo = algo_names[1]
                    trigger_solve()
                elif event.key == pygame.K_3 and len(algo_names) >= 3:
                    current_algo = algo_names[2]
                    trigger_solve()
                elif event.key == pygame.K_SPACE:
                    trigger_solve()
                elif event.key == pygame.K_c:
                    reset_search()
                elif event.key == pygame.K_f:
                    fog_of_war = not fog_of_war
                elif event.key == pygame.K_r:
                    new_grid, _, _ = generate_fn(rows=rows, cols=cols)
                    grid = [row[:] for row in new_grid]
                    trigger_solve()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                target = cell_from_mouse(event.pos)
                if target:
                    r, c = target
                    val = grid[r][c]
                    if event.button == 1:  # Left click: draw/erase wall
                        reset_search()
                        if val == "#":
                            grid[r][c] = "."
                            draw_mode = "ERASE"
                        elif val == ".":
                            grid[r][c] = "#"
                            draw_mode = "WALL"
                    elif event.button == 3:  # Right click: pick up S or E
                        if val in ("S", "E"):
                            reset_search()
                            move_endpoint = val

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    draw_mode = None
                elif event.button == 3 and move_endpoint:
                    target = cell_from_mouse(event.pos)
                    if target:
                        tr, tc = target
                        if grid[tr][tc] == ".":
                            # Remove old endpoint position
                            for rr in range(rows):
                                for cc in range(cols):
                                    if grid[rr][cc] == move_endpoint:
                                        grid[rr][cc] = "."
                            grid[tr][tc] = move_endpoint
                    move_endpoint = None

            elif event.type == pygame.MOUSEMOTION and draw_mode:
                target = cell_from_mouse(event.pos)
                if target:
                    r, c = target
                    if grid[r][c] not in ("S", "E"):
                        grid[r][c] = "#" if draw_mode == "WALL" else "."

        # Step animation
        if state == "ANIMATING":
            if visit_idx < len(visited_order):
                visited_set.add(visited_order[visit_idx])
                visit_idx += 1
            elif path_idx < len(path):
                path_set.add(path[path_idx])
                path_idx += 1
            else:
                state = "DONE" if path else "NO_PATH"

        # Draw HUD
        screen.fill(COLORS["HUD_BG"])
        fog_label = "ON" if fog_of_war else "OFF"
        steps_label = str(len(path) - 1) if path else ("-" if state != "NO_PATH" else "None")
        top_text = (
            f"Algo: {current_algo}   |   State: {state}   |   "
            f"Explored: {len(visited_set)}   |   Path: {steps_label}   |   Fog: {fog_label}"
        )
        hint_text = (
            "[1] BFS  [2] DFS  [3] A*   |   [SPACE] Solve   [C] Clear   "
            "[F] Fog   [R] New Maze   |   L-Click: Wall   R-Click Drag: Move S/E"
        )
        screen.blit(font_main.render(top_text, True, COLORS["TEXT"]), (12, 10))
        screen.blit(font_sub.render(hint_text, True, COLORS["MUTED"]), (12, 38))

        # Draw Maze Grid
        for r in range(rows):
            for c in range(cols):
                cell = grid[r][c]
                if cell == "#":
                    color = COLORS["WALL"]
                elif cell == "S":
                    color = COLORS["START"]
                elif cell == "E":
                    color = COLORS["GOAL"]
                elif (r, c) in path_set:
                    color = COLORS["PATH"]
                elif (r, c) in visited_set:
                    color = COLORS["VISITED"]
                else:
                    color = COLORS["OPEN"]

                if fog_of_war and cell not in ("S", "E"):
                    if not _is_visible_in_fog(r, c, visited_set, fog_radius=2):
                        color = COLORS["FOG"]

                rect = pygame.Rect(
                    c * cell_size,
                    hud_height + r * cell_size,
                    cell_size - 1,
                    cell_size - 1,
                )
                pygame.draw.rect(screen, color, rect)

        pygame.display.flip()
        clock.tick(fps)

    pygame.quit()
