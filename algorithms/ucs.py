from algorithms.best_first import best_first

def ucs():
    return best_first(lambda g, h: g)        # cheapest path so far