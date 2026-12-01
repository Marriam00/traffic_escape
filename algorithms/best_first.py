# One generic search used by UCS, Greedy and A*.
# The only difference between them is the priority function.

import heapq
import itertools
import time
from game import initial_state, successors, is_goal, heuristic


def build_path(parent, state):
    # Walk back from the goal to the start to recover the cars pressed.
    path = []
    while parent[state] is not None:
        state, car = parent[state]
        path.append(car)
    return path[::-1]


def best_first(priority):
    # priority(g, h) -> number. The state with the LOWEST number is expanded first.
    start_time = time.time()
    start = initial_state()

    counter = itertools.count()   # tie-breaker so heapq never compares two states
    best_g = {start: 0}           # cheapest known cost to reach each state
    parent = {start: None}
    frontier = [(priority(0, heuristic(start)), next(counter), 0, start)]
    expanded = 0

    while frontier:
        _, _, g, state = heapq.heappop(frontier)

        if g > best_g[state]:
            continue              # outdated entry: we already found a cheaper way here
        expanded += 1

        if is_goal(state):
            return build_path(parent, state), expanded, time.time() - start_time

        for new_state, car, cost in successors(state):
            new_g = g + cost
            if new_state not in best_g or new_g < best_g[new_state]:
                best_g[new_state] = new_g
                parent[new_state] = (state, car)
                h = heuristic(new_state)
                heapq.heappush(frontier, (priority(new_g, h), next(counter), new_g, new_state))

    return None, expanded, time.time() - start_time