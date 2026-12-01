from algorithms.best_first import best_first


def ucs(max_nodes=None):
    return best_first(lambda g, h: g, max_nodes)