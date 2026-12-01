# main.py
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.greedy import greedy
from algorithms.astar import astar
from algorithms.genetic import genetic

runs = [
    ("DFS", dfs),
    ("UCS", ucs),
    ("Greedy", greedy),
    ("A*", astar),
    ("Genetic", genetic),
]

print(f"{'Algorithm':<10}{'Moves':<8}{'Nodes':<10}{'Time (s)':<10}")
for name, run in runs:
    path, nodes, elapsed = run()
    moves = len(path) if path else "-"
    print(f"{name:<10}{str(moves):<8}{nodes:<10}{elapsed:<10.6f}")