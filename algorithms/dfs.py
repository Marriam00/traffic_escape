# Depth-First Search: always expand the most recently added state (a stack).

import time
from game import initial_state, successors, is_goal


def build_path(parent, state):
    # Walk back from the goal to the start to recover the cars pressed.
    path = []
    while parent[state] is not None:
        state, car = parent[state]
        path.append(car)
    return path[::-1]


def dfs():
    start_time = time.time()
    start = initial_state()

    stack = [start]
    parent = {start: None}   # state -> (previous state, car pressed); also acts as "visited"
    expanded = 0

    while stack:
        state = stack.pop()          # take the LAST added state (this is what makes it DFS)
        expanded += 1

        if is_goal(state):
            return build_path(parent, state), expanded, time.time() - start_time

        # reversed() so the first successor ends up on top of the stack
        for new_state, car, cost in reversed(successors(state)):
            if new_state not in parent:      # skip states we already saw
                parent[new_state] = (state, car)
                stack.append(new_state)

    return None, expanded, time.time() - start_time   # no solution found