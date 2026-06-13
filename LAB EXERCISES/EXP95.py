
def hamiltonian_cycle(n, edges):
    """Find if Hamiltonian cycle exists"""
    graph = [set() for _ in range(n)]
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
    
    visited = [False] * n
    path = [0]
    
    def backtrack():
        if len(path) == n:
            return 0 in graph[path[-1]]
        
        for next_node in range(n):
            if not visited[next_node] and next_node in graph[path[-1]]:
                visited[next_node] = True
                path.append(next_node)
                
                if backtrack():
                    return True
                
                path.pop()
                visited[next_node] = False
        
        return False
    
    visited[0] = True
    return backtrack()

print("Hamiltonian Cycle Verification")
print()

n = 4
edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
result = hamiltonian_cycle(n, edges)
print(f"n = {n}")
print(f"Edges: {edges}")
print(f"Hamiltonian Cycle Exists: {result}")
print(f"Example cycle: 0 -> 1 -> 2 -> 3 -> 0")
