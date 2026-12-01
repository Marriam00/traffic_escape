# Level 1: 30 cars on a 12 x 8 grid (row, col), winding lanes.
# body: the 2 cells the car stands on. path: cells it drives through to leave.
# A car is blocked by every car whose body sits on one of its path cells.

ROWS, COLS = 12, 8

CARS = {
    "C00": {"body": [(6, 0), (6, 1)], "path": [(6, 2), (6, 3), (6, 4), (6, 5), (7, 5), (8, 5), (9, 5), (9, 6), (9, 7)]},
    "C01": {"body": [(0, 4), (0, 3)], "path": [(0, 2), (0, 1), (0, 0)]},
    "C02": {"body": [(10, 0), (10, 1)], "path": [(10, 2), (11, 2)]},
    "C03": {"body": [(2, 1), (2, 2)], "path": [(2, 3), (2, 4), (2, 5), (2, 6), (2, 7)]},
    "C04": {"body": [(5, 2), (5, 1)], "path": [(5, 0)]},
    "C05": {"body": [(8, 2), (8, 1)], "path": [(8, 0)]},
    "C06": {"body": [(9, 6), (8, 6)], "path": [(7, 6), (6, 6), (5, 6), (4, 6), (4, 7)]},
    "C07": {"body": [(2, 7), (1, 7)], "path": [(0, 7)]},
    "C08": {"body": [(9, 3), (10, 3)], "path": [(11, 3)]},
    "C09": {"body": [(3, 5), (2, 5)], "path": [(1, 5), (0, 5)]},
    "C10": {"body": [(3, 2), (3, 1)], "path": [(3, 0)]},
    "C11": {"body": [(10, 4), (10, 5)], "path": [(10, 6), (10, 7), (11, 7)]},
    "C12": {"body": [(7, 4), (7, 3)], "path": [(7, 2), (7, 1), (7, 0)]},
    "C13": {"body": [(4, 3), (4, 2)], "path": [(4, 1), (4, 0)]},
    "C14": {"body": [(9, 5), (9, 4)], "path": [(9, 3), (9, 2), (9, 1), (10, 1), (10, 0)]},
    "C15": {"body": [(4, 7), (5, 7)], "path": [(6, 7)]},
    "C16": {"body": [(1, 3), (1, 2)], "path": [(1, 1), (1, 0)]},
    "C17": {"body": [(4, 0), (5, 0)], "path": [(6, 0)]},
    "C18": {"body": [(2, 4), (3, 4)], "path": [(4, 4), (5, 4), (5, 5), (4, 5), (3, 5), (3, 6), (3, 7)]},
    "C19": {"body": [(3, 3), (2, 3)], "path": [(1, 3), (0, 3)]},
    "C20": {"body": [(11, 2), (11, 1)], "path": [(11, 0)]},
    "C21": {"body": [(1, 5), (1, 6)], "path": [(1, 7)]},
    "C22": {"body": [(11, 7), (11, 6)], "path": [(11, 5)]},
    "C23": {"body": [(7, 6), (7, 5)], "path": [(7, 4), (8, 4), (9, 4), (10, 4), (11, 4)]},
    "C24": {"body": [(3, 6), (2, 6)], "path": [(1, 6), (0, 6)]},
    "C25": {"body": [(5, 5), (5, 6)], "path": [(5, 7)]},
    "C26": {"body": [(9, 2), (9, 1)], "path": [(9, 0)]},
    "C27": {"body": [(0, 0), (1, 0)], "path": [(2, 0)]},
    "C28": {"body": [(6, 7), (7, 7)], "path": [(8, 7)]},
    "C29": {"body": [(0, 6), (0, 5)], "path": [(0, 4)]},
}


def compute_blocked_by(cars):
    owner = {}
    for name, car in cars.items():
        for cell in car["body"]:
            owner[cell] = name
    result = {}
    for name, car in cars.items():
        result[name] = sorted({owner[c] for c in car["path"]
                               if c in owner and owner[c] != name})
    return result