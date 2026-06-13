def hamiltonian_path_exists(n, edges):
    """Check if Hamiltonian path exists (NP problem)"""
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * n
    
    def dfs(node, count):
        visited[node] = True
        count += 1
        
        if count == n:
            return True
        
        for neighbor in graph[node]:
            if not visited[neighbor]:
                if dfs(neighbor, count):
                    return True
        
        visited[node] = False
        return False
    
    for start in range(n):
        visited = [False] * n
        if dfs(start, 0):
            return True
    
    return False

print("Hamiltonian Path (NP Problem)")
print()

V = ['A', 'B', 'C', 'D']
edges = [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')]
edges_numeric = [(0, 1), (1, 2), (2, 3), (3, 0)]

result = hamiltonian_path_exists(4, edges_numeric)
print(f"Vertices: {V}")
print(f"Edges: {edges}")
print(f"Hamiltonian Path Exists: {result}")
print(f"Example Path: A -> B -> C -> D")
