import pygame

COLORS = {
    "#": (30, 34, 42),      # Wall
    ".": (240, 244, 248),   # Open path
    "S": (46, 204, 113),    # Start (green)
    "E": (231, 76, 60),     # End (red)
    "VISITED": (133, 193, 233),
    "PATH": (241, 196, 15),
}


def animate_solution(grid, visited_order, path, cell_size=28, fps=60):
    pygame.init()
    rows, cols = len(grid), len(grid[0])
    screen = pygame.display.set_mode((cols * cell_size, rows * cell_size))
    pygame.display.set_caption("Python Maze Solver")
    clock = pygame.time.Clock()

    visited_set = set()
    path_set = set()
    visit_idx = 0
    path_idx = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if visit_idx < len(visited_order):
            visited_set.add(visited_order[visit_idx])
            visit_idx += 1
        elif path_idx < len(path):
            path_set.add(path[path_idx])
            path_idx += 1

        for r in range(rows):
            for c in range(cols):
                cell = grid[r][c]
                color = COLORS.get(cell, COLORS["."])

                if (r, c) in path_set and cell not in ("S", "E"):
                    color = COLORS["PATH"]
                elif (r, c) in visited_set and cell not in ("S", "E"):
                    color = COLORS["VISITED"]

                rect = pygame.Rect(c * cell_size, r * cell_size, cell_size - 1, cell_size - 1)
                pygame.draw.rect(screen, color, rect)

        pygame.display.flip()
        clock.tick(fps)

    pygame.quit()
