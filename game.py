# Core game logic: state, rules, goal test, and heuristic.

from level import CARS, compute_blocked_by

# For each car, the list of cars that block its path.
blocked_by = compute_blocked_by(CARS)

START_HEARTS = 4


def set_level(cars):
    # Switch the game to another level.
    global blocked_by
    blocked_by = compute_blocked_by(cars)


def initial_state():
    return (frozenset(blocked_by.keys()), START_HEARTS)


def can_exit(car, remaining):
    return all(blocker not in remaining for blocker in blocked_by[car])


def is_goal(state):
    remaining, hearts = state
    return len(remaining) == 0


def successors(state):
    remaining, hearts = state
    if hearts == 0:
        return []
    result = []
    for car in sorted(remaining):
        if can_exit(car, remaining):
            new_state = (remaining - {car}, hearts)
        else:
            new_state = (remaining, hearts - 1)
        result.append((new_state, car, 1))
    return result


def heuristic(state):
    return len(state[0])