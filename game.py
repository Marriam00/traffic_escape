from level import CARS, compute_blocked_by

blocked_by = compute_blocked_by(CARS)

START_HEARTS = 4


def initial_state():
    # A state is a tuple: (cars still on the board, hearts left).
    # frozenset is an immutable set, so the state can be stored in a "visited" set.
    return (frozenset(blocked_by.keys()), START_HEARTS)


def can_exit(car, remaining):
    # A car can leave only if none of the cars blocking it are still on the board.
    return all(blocker not in remaining for blocker in blocked_by[car])


def is_goal(state):
    # Goal: the board is empty.
    remaining, hearts = state
    return len(remaining) == 0


def successors(state):
    # Returns every possible move from this state as a list of
    # (new_state, car_pressed, cost).
    remaining, hearts = state

    # No hearts left means we lost, so there are no more moves.
    if hearts == 0:
        return []

    result = []
    for car in sorted(remaining):
        if can_exit(car, remaining):
            # Correct move: the car leaves the board.
            new_state = (remaining - {car}, hearts)
        else:
            # Wrong move: we lose a heart and the car stays in place.
            new_state = (remaining, hearts - 1)
        result.append((new_state, car, 1))
    return result


def heuristic(state):
    # Estimated distance to the goal: the number of cars still on the board.
    # Used later by Greedy and A*.
    return len(state[0])