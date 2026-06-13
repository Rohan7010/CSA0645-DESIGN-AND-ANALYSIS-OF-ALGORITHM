# EXP94.py - Hamiltonian Cycle

def hamiltonian_cycle(n, edges):
    """Find Hamiltonian cycle in graph"""
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    
    path = [-1] * n
    path[0] = 0
    
    def is_safe(node, pos):
        if node not in graph[path[pos - 1]]:
            return False
        
        for i in range(pos):
            if path[i] == node:
                return False
        
        return True
    
    def backtrack(pos):
        if pos == n:
            return 0 in graph[path[pos - 1]]
        
        for node in range(1, n):
            if is_safe(node, pos):
                path[pos] = node
                if backtrack(pos + 1):
                    return True
                path[pos] = -1
        
        return False
    
    if backtrack(1):
        return path + [0]
    return None

print("Hamiltonian Cycle Problem")
print()

print("Test 1:")
n1 = 5
edges1 = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (2, 4), (4, 0)]
result1 = hamiltonian_cycle(n1, edges1)
print(f"n = {n1}, edges = {edges1}")
print(f"Hamiltonian Cycle: {result1}")
print()

print("Test 2:")
n2 = 4
edges2 = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
result2 = hamiltonian_cycle(n2, edges2)
print(f"n = {n2}, edges = {edges2}")
print(f"Hamiltonian Cycle: {result2}")
