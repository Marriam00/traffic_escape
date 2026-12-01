import time
from game import initial_state, successors, is_goal


def build_path(parent, state):
    path = []
    while parent[state] is not None:
        state, car = parent[state]
        path.append(car)
    return path[::-1]


def dfs(max_nodes=None):
    start_time = time.perf_counter()
    start = initial_state()

    stack = [start]
    parent = {start: None}
    expanded = 0

    while stack:
        state = stack.pop()
        expanded += 1

        if is_goal(state):
            return build_path(parent, state), expanded, time.perf_counter() - start_time

        if max_nodes and expanded >= max_nodes:
            break

        for new_state, car, cost in reversed(successors(state)):
            if new_state not in parent:
                parent[new_state] = (state, car)
                stack.append(new_state)

    return None, expanded, time.perf_counter() - start_time