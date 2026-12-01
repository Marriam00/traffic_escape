from game import initial_state, successors, blocked_by

# Print the blocked_by table that level.py computed from the geometry.
print("blocked_by:")
for car, blockers in blocked_by.items():
    print(" ", car, "is blocked by", blockers)

print()

state = initial_state()
print("Start:", sorted(state[0]), "hearts:", state[1])

for new_state, car, cost in successors(state):
    print("Press", car, "->", sorted(new_state[0]), "hearts:", new_state[1])