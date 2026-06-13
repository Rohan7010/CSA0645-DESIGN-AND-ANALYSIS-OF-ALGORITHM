def greedy_set_cover(universe, sets):
    """Greedy approximation for set cover"""
    uncovered = set(universe)
    cover = []
    
    while uncovered:
        best_set = max(sets, key=lambda s: len(s & uncovered))
        cover.append(best_set)
        uncovered -= best_set
    
    return cover

print("Set Cover Problem")
print()

U = {1, 2, 3, 4, 5, 6, 7}
sets = [{1, 2, 3}, {2, 4}, {3, 4, 5, 6}, {4, 5}, {5, 6, 7}, {6, 7}]

result = greedy_set_cover(U, sets)
print(f"Universe U = {U}")
print(f"Sets S = {[set(s) for s in sets]}")
print(f"Greedy Set Cover: {[set(s) for s in result]}")
print(f"Number of sets used: {len(result)}")
print(f"Optimal would use: 2 sets (approximately)")
