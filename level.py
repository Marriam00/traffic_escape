# Level data and the function that computes blocked_by from the geometry.
# Cells are (row, col). The grid is 6x6.
# body: cells the car occupies now. path: cells it will drive through to exit.

CARS = {
    "A": {"body": [(0, 1), (0, 2)], "path": [(0, 3), (0, 4), (0, 5)]},
    "B": {"body": [(2, 2), (1, 2)], "path": [(0, 2)]},
    "C": {"body": [(4, 2), (3, 2)], "path": [(2, 2), (1, 2), (0, 2)]},
    "D": {"body": [(4, 4), (4, 5)], "path": [(4, 3), (4, 2), (4, 1), (4, 0)]},
    "E": {"body": [(3, 5), (2, 5)], "path": [(4, 5), (5, 5)]},
}


def compute_blocked_by(cars):
    # Car X blocks car Y if any cell of X's body lies on Y's path.
    blocked_by = {}
    for car, data in cars.items():
        path_cells = set(data["path"])
        blocked_by[car] = [
            other
            for other, other_data in cars.items()
            if other != car and path_cells & set(other_data["body"])
        ]
    return blocked_by