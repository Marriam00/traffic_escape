blocked_by = {
    "A": [],
    "B": ["A"],
    "C": ["B"],
}

def can_exit(car, remaining):
    # العربية تخرج لو مفيش حد من معطّليها لسه موجود
    return all(b not in remaining for b in blocked_by[car])

remaining = {"A", "B", "C"}
for car in ["C", "A", "B"]:
    print(car, "out", can_exit(car, remaining))