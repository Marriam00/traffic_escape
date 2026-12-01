from algorithms.best_first import best_first

def astar():
    return best_first(lambda g, h: g + h)    # cost so far + estimate to goal