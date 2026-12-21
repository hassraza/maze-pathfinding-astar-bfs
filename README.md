# Maze pathfinding with A* and BFS

Draw walls on a 10 × 10 grid and compare three ways to find a shortest path. Each move goes up, down, left or right and costs one step. The Python app uses PyQt6 and runs from a single file, [main.py](main.py).

## Same maze, two shortest routes

| A* · Manhattan | A* · Euclidean | Breadth-first search |
|:---:|:---:|:---:|
| ![Manhattan route via column 7](screenshots/manhattan.png) | ![Euclidean route via column 5](screenshots/euclidean.png) | ![BFS route via column 7](screenshots/bfs.png) |
| 34 steps · 63 expanded | 34 steps · 63 expanded | 34 steps · 63 expanded |

Look at the first turn. Euclidean A* turns down at column 5. Manhattan A* and BFS continue to column 7. Both routes meet at row 5, column 9 and follow the same detour to the left edge. All three searches expanded every open cell on this maze. Other layouts can give different counts.

## Run in Spyder

1. Download the ZIP from **Code → Download ZIP** and extract it.
2. Open **main.py** in Spyder. If PyQt6 is missing, run `%pip install PyQt6` in the IPython console and restart the kernel.
3. Press **F5**. The grid opens in a separate window.

Or run these commands from the project folder in a terminal with Python installed.

```sh
python -m pip install -r requirements.txt
python main.py
```

## Try the example

Choose **Wall / erase** and click the squares marked `#`. Click again to erase. Leave the green start and red goal in their corners, or use **Move start** and **Move goal** to try a different route.

```text
S.........
.###.#.##.
...#.#....
##.#.###.#
..........
########..
..........
.#.##.#.#.
.#########
.........G
```

Select an algorithm and click **Find path**. Blue squares show the route. The console prints one-based (row, column) coordinates, including both endpoints. A 34-step route lists 35 cells. Switch algorithms and click **Find path** again to keep the walls. **Reset** clears the grid.

## How the searches work

- **BFS** uses a first-in, first-out queue to visit cells in order of distance from the start.
- **A*** uses a priority queue ordered by `f = g + h`. The cost so far is `g`. Manhattan estimates the remaining cost with `|Δrow| + |Δcolumn|`, while Euclidean uses straight-line distance.
- Both record each cell's predecessor to reconstruct the route. The expansion count includes the start and goal. If no route exists, the app reports it.
