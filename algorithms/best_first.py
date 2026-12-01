import heapq
import itertools
import time
from game import initial_state, successors, is_goal, heuristic


def build_path(parent, state):
    path = []
    while parent[state] is not None:
        state, car = parent[state]
        path.append(car)
    return path[::-1]


def best_first(priority, max_nodes=None):
    start_time = time.perf_counter()
    start = initial_state()

    counter = itertools.count()
    best_g = {start: 0}
    parent = {start: None}
    frontier = [(priority(0, heuristic(start)), next(counter), 0, start)]
    expanded = 0

    while frontier:
        _, _, g, state = heapq.heappop(frontier)

        if g > best_g[state]:
            continue
        expanded += 1

        if is_goal(state):
            return build_path(parent, state), expanded, time.perf_counter() - start_time

        if max_nodes and expanded >= max_nodes:
            break

        for new_state, car, cost in successors(state):
            new_g = g + cost
            if new_state not in best_g or new_g < best_g[new_state]:
                best_g[new_state] = new_g
                parent[new_state] = (state, car)
                h = heuristic(new_state)
                heapq.heappush(frontier, (priority(new_g, h), next(counter), new_g, new_state))

    return None, expanded, time.perf_counter() - start_time