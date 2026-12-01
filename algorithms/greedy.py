from algorithms.best_first import best_first


def greedy(max_nodes=None):
    return best_first(lambda g, h: h, max_nodes)