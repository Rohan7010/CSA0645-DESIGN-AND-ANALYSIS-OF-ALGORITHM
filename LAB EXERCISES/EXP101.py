def vertex_cover_approx(n, edges):
    """Greedy approximation for vertex cover"""
    uncovered = set(edges)
    cover = set()
    
    while uncovered:
        u, v = uncovered.pop()
        cover.add(u)
        cover.add(v)
        
        uncovered = {(a, b) for a, b in uncovered if a not in cover and b not in cover}
    
    return sorted(cover)

def vertex_cover_exact(n, edges):
    """Brute force exact vertex cover"""
    min_cover = None
    min_size = float('inf')
    
    for mask in range(1 << n):
        cover = {i for i in range(n) if (mask >> i) & 1}
        
        if all(u in cover or v in cover for u, v in edges):
            if len(cover) < min_size:
                min_size = len(cover)
                min_cover = cover
    
    return sorted(min_cover) if min_cover else []

print("Vertex Cover Problem")
print()

n = 5
edges = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4)]

approx = vertex_cover_approx(n, edges)
exact = vertex_cover_exact(n, edges)

print(f"Graph: {n} vertices, edges = {edges}")
print(f"Approximation: {approx} (size: {len(approx)})")
print(f"Exact solution: {exact} (size: {len(exact)})")
print(f"Approximation ratio: {len(approx) / len(exact):.2f}")
