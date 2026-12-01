from algorithms.best_first import best_first

def greedy():
    return best_first(lambda g, h: h)        # closest to the goal (by estimate)