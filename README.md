# Traffic Escape

Traffic Escape is an AI-based game that uses search algorithms to solve a traffic-clearing puzzle. The project implements five algorithms (DFS, UCS, Greedy, A\*, and a Genetic Algorithm), compares their performance, and shows them solving the level in a Pygame interface.

## The Game

- The board contains cars. Each car stands on 2 cells and has a **lane**: the cells it must drive through to leave the board.
- Pressing a car makes it leave **if every cell of its lane is free** (no other car is standing on it).
- If the lane is blocked, the press fails and the player **loses a heart**. The player starts with 4 hearts.
- The goal is to remove all cars before running out of hearts.

## Problem Formulation

| Element | Definition |
|---|---|
| **State** | `(remaining_cars, hearts)` |
| **Initial state** | all cars on the board, 4 hearts |
| **Actions** | press any car that is still on the board |
| **Transition** | car's lane is free: the car is removed. Otherwise: lose 1 heart |
| **Goal test** | no cars remain |
| **Step cost** | 1 per press |
| **Heuristic** | number of cars still on the board (admissible: each car needs at least one press) |

`blocked_by` is precomputed for every car (the cars whose bodies sit on its lane), so checking whether a car can leave is fast.

## Algorithms

| Algorithm | Type | Notes |
|---|---|---|
| **DFS** | Uninformed | Fast, but not optimal: it may press blocked cars and waste hearts. |
| **UCS** | Uninformed | Optimal, but expands the most nodes because it has no guidance. |
| **Greedy Best-First** | Informed (`h`) | Very fast here because the heuristic is very accurate. Not optimal in general. |
| **A\*** | Informed (`g + h`) | Optimal, since the heuristic is admissible. |
| **Genetic Algorithm** | Local / evolutionary | Evolves sequences of presses (selection, crossover, mutation, elitism). Randomized, so results vary between runs. |

DFS, UCS, Greedy and A\* share the same game logic in `game.py`. UCS, Greedy and A\* are built on one best-first search in `algorithms/best_first.py` that differs only in its priority function.

## Results

Run on the included level (30 cars, 12 x 8 grid):

| Algorithm | Moves | Nodes | Time (s) |
|---|---|---|---|
| DFS | 33 | 39 | 0.0005 |
| UCS | 30 | 238,568 | 5.66 |
| Greedy | 30 | 31 | 0.0005 |
| A\* | 30 | 47,728 | 1.12 |
| Genetic | 31 | 6,704 | 0.13 |

Times depend on the machine, and the Genetic results change from run to run.

**Observations**

- **Moves = number of cars** means the solution had zero mistakes (an optimal solution). UCS, Greedy and A\* are optimal here. DFS and Genetic made mistakes and lost hearts.
- **UCS** expands by far the most nodes. It explores every cheaper state without knowing where the goal is.
- **A\*** is optimal and expands about 5x fewer nodes than UCS.
- **Greedy** is the fastest because the heuristic (cars left) is exact for this game. It is not guaranteed to be optimal on other problems.
- For the **Genetic** algorithm, "Nodes" means the number of candidate solutions evaluated, so it is not directly comparable with the search algorithms.

## Project Structure

```
traffic_escape/
├── algorithms/
│   ├── best_first.py   # shared best-first search (used by UCS, Greedy, A*)
│   ├── dfs.py
│   ├── ucs.py
│   ├── greedy.py
│   ├── astar.py
│   └── genetic.py
├── game.py             # state, rules, goal test, heuristic
├── level.py            # level data (cars, bodies, lanes)
├── main.py             # command-line comparison table
├── gui.py              # Pygame interface
└── README.md
```

## How to Run

Requires Python 3 and Pygame:

```
pip install pygame
```

Compare the algorithms in the terminal:

```
python main.py
```

Open the game:

```
python gui.py
```

On Windows with several Python installations, use `py main.py` and `py gui.py` instead.

## GUI Controls

- **Click a car** to press it. It drives out if its lane is free, otherwise you lose a heart.
- **DFS / UCS / Greedy / A\* / Genetic** buttons solve the level with that algorithm and play the solution move by move. The panel shows the number of moves, nodes expanded and time.
- **Reset** restarts the level.

## Level Format

Each car in `level.py` is described by its body and lane:

```python
CARS = {
    "C00": {"body": [(2, 1), (2, 2)], "path": [(2, 3), (2, 4), (2, 5)]},
    ...
}
```

Cells are `(row, col)`. A car is blocked by any car whose body is on one of its lane cells.
