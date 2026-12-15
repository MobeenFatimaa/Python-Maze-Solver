from src.generator import generate_maze
from src.solvers import solve_astar, solve_bfs, solve_dfs
from src.visualizer import run_interactive_maze


def main():
    grid, _, _ = generate_maze(rows=21, cols=31)
    solvers = {
        "BFS": solve_bfs,
        "DFS": solve_dfs,
        "A*": solve_astar,
    }
    run_interactive_maze(
        initial_grid=grid,
        solvers=solvers,
        generate_fn=generate_maze,
        default_algo="A*",
        cell_size=26,
        fps=90,
    )


if __name__ == "__main__":
    main()
