import time
from src.generator import generate_maze
from src.loader import print_maze
from src.solvers import solve_bfs, solve_dfs, solve_astar
from src.visualizer import animate_solution


def main():
    grid, start, goal = generate_maze(rows=21, cols=31)

    algorithms = {
        "BFS": solve_bfs,
        "DFS": solve_dfs,
        "A*": solve_astar,
    }

    results = {}
    for name, solver in algorithms.items():
        t0 = time.perf_counter()
        path, visited = solver(grid, start, goal)
        elapsed_ms = (time.perf_counter() - t0) * 1000
        results[name] = (path, visited)
        print(
            f"{name:<5} | Path steps: {len(path) - 1:<4} | "
            f"Explored cells: {len(visited):<5} | Time: {elapsed_ms:.2f} ms"
        )

    # Visualize A* in Pygame
    astar_path, astar_visited = results["A*"]
    print("\nTerminal preview (A*):")
    print_maze(grid, astar_path)
    animate_solution(grid, astar_visited, astar_path, cell_size=24, fps=60)


if __name__ == "__main__":
    main()
