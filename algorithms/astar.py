from algorithms.best_first import best_first


def astar(max_nodes=None):
    return best_first(lambda g, h: g + h, max_nodes)