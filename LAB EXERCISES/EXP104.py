def greedy_max_cut(n, edges, weights):
    """Greedy approximation for maximum cut"""
    cut_s = set()
    cut_t = set(range(n))
    
    for u in range(n):
        s_edges = sum(weights[edges.index((u, v))] for u, v in edges if u == u and v in cut_t)
        t_edges = sum(weights[edges.index((u, v))] for u, v in edges if u == u and v in cut_s)
        
        if t_edges > s_edges:
            cut_s.add(u)
            cut_t.discard(u)
    
    cut_edges = [(u, v) for u, v in edges if (u in cut_s and v in cut_t) or (u in cut_t and v in cut_s)]
    cut_weight = sum(weights[edges.index((u, v))] for u, v in cut_edges)
    
    return cut_edges, cut_weight

def optimal_max_cut(n, edges, weights):
    """Brute force optimal maximum cut"""
    best_cut = []
    best_weight = 0
    
    for mask in range(1 << n):
        s = {i for i in range(n) if (mask >> i) & 1}
        t = set(range(n)) - s
        
        cut_weight = 0
        cut_edges = []
        
        for i, (u, v) in enumerate(edges):
            if (u in s and v in t) or (u in t and v in s):
                cut_weight += weights[i]
                cut_edges.append((u, v))
        
        if cut_weight > best_weight:
            best_weight = cut_weight
            best_cut = cut_edges
    
    return best_cut, best_weight

print("Maximum Cut Problem")
print()

n = 4
edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
weights = [2, 1, 3, 4, 2]

print(f"Graph: {n} vertices, edges = {edges}")
print(f"Edge weights: {weights}")
opt_cut, opt_weight = optimal_max_cut(n, edges, weights)
print(f"Optimal maximum cut: {opt_cut}, weight = {opt_weight}")
