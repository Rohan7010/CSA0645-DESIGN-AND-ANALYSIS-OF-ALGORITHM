def first_fit(weights, capacity):
    """First-Fit bin packing"""
    bins = []
    
    for weight in weights:
        placed = False
        for i, bin_weight in enumerate(bins):
            if bin_weight + weight <= capacity:
                bins[i] += weight
                placed = True
                break
        
        if not placed:
            bins.append(weight)
    
    return bins

def best_fit(weights, capacity):
    """Best-Fit bin packing"""
    bins = []
    
    for weight in weights:
        best_idx = -1
        min_space = capacity + 1
        
        for i, bin_weight in enumerate(bins):
            if bin_weight + weight <= capacity:
                space = capacity - (bin_weight + weight)
                if space < min_space:
                    min_space = space
                    best_idx = i
        
        if best_idx != -1:
            bins[best_idx] += weight
        else:
            bins.append(weight)
    
    return bins

print("Bin Packing Heuristics")
print()

weights = [4, 8, 1, 4, 2, 1]
capacity = 10

ff = first_fit(weights, capacity)
bf = best_fit(weights, capacity)

print(f"Weights: {weights}")
print(f"Bin capacity: {capacity}")
print(f"First-Fit bins: {len(ff)} bins, weights: {ff}")
print(f"Best-Fit bins: {len(bf)} bins, weights: {bf}")
