## Demo

![Interactive Maze Solver Demo](assets/demo1.gif)

---

# Interactive Python Maze Solver

An interactive Python pathfinding and maze visualization project built with **Pygame**. It lets you generate solvable mazes, compare classic graph search algorithms (**BFS**, **DFS**, and **A\***), edit walls and endpoints on the fly, and explore with an optional **Fog-of-War** mode.

## Key Features

- **Multiple Search Algorithms:** Compare **Breadth-First Search (BFS)**, **Depth-First Search (DFS)**, and **A\* (A-Star with Manhattan heuristic)** with live counts of explored cells and final path steps.
- **Random Maze Generator:** Generates solvable odd-dimension mazes using a recursive backtracker algorithm.
- **Interactive Grid Editor:** Left-click (or click-and-drag) to draw or erase walls, and right-click-drag to reposition **Start (`S`)** or **Goal (`E`)**.
- **Fog-of-War Mode:** Toggle a limited visibility radius around explored cells to observe how each algorithm searches in the dark.
- **Live On-Screen HUD:** Displays the active algorithm, solver state, explored cell count, path length, fog status, and keyboard/mouse shortcuts.
- **File Loader & Terminal Preview:** Load custom ASCII mazes from `.txt` files and inspect solutions in the console.

## Project Structure

    maze_solver/
    ├── mazes/
    │   └── sample.txt          # Custom ASCII maze map
    ├── src/
    │   ├── __init__.py
    │   ├── loader.py           # Load & render ASCII mazes from text files
    │   ├── solvers.py          # BFS, DFS, and A* pathfinding implementations
    │   ├── generator.py        # Random solvable maze generator
    │   └── visualizer.py       # Interactive Pygame renderer, HUD, and controls
    ├── main.py                 # Application entry point
    ├── requirements.txt        # Python dependencies
    └── README.md

## Installation

### 1. Clone or Create the Project Directory

Navigate into the project directory:

    cd maze_solver

### 2. Create and Activate a Virtual Environment (Recommended)

    python -m venv .venv

**Windows (PowerShell):**

    .\.venv\Scripts\Activate.ps1

**macOS / Linux:**

    source .venv/bin/activate

### 3. Install Dependencies

    pip install -r requirements.txt

## Usage

Run the interactive visualizer from the project root:

    python main.py

## Controls

| Input | Action |
|---|---|
| `1` | Switch to **BFS** and solve |
| `2` | Switch to **DFS** and solve |
| `3` | Switch to **A\*** and solve |
| `SPACE` | Re-run / replay the active algorithm |
| `C` | Clear visited cells and solution path |
| `F` | Toggle **Fog-of-War** mode |
| `R` | Generate a new random maze |
| `Left Click` (or drag) | Toggle / draw or erase walls (`#` / `.`) |
| `Right Click` (drag) | Move **Start (`S`)** or **Goal (`E`)** to an open cell |

## Future Enhancements

- Weighted terrain tiles (e.g., mud or water) with Dijkstra / weighted A* support.
- Save and load custom-edited mazes directly from the UI.
- Side-by-side benchmark summary screen comparing execution time and optimality across algorithms.

## License

This project is open-source and available under the **MIT License**.
