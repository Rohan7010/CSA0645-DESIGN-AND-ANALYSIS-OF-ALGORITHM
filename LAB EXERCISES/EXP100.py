def solve_3sat(clauses, num_vars):
    """Solve 3-SAT by trying all assignments"""
    for assignment in range(1 << num_vars):
        satisfies = True
        
        for clause in clauses:
            clause_result = False
            
            for lit in clause:
                var = abs(lit) - 1
                var_value = (assignment >> var) & 1
                lit_value = var_value if lit > 0 else not var_value
                
                clause_result = clause_result or lit_value
            
            if not clause_result:
                satisfies = False
                break
        
        if satisfies:
            solution = {}
            for i in range(num_vars):
                solution[f'x{i+1}'] = bool((assignment >> i) & 1)
            return True, solution
    
    return False, None

print("3-SAT Problem (NP-Complete)")
print()

clauses = [(1, 2, -3), (-1, 2, 4), (3, -4, 5)]
num_vars = 5

result, solution = solve_3sat(clauses, num_vars)
print(f"3-SAT Formula: (x1 ∨ x2 ∨ ¬x3) ∧ (¬x1 ∨ x2 ∨ x4) ∧ (x3 ∨ ¬x4 ∨ x5)")
print(f"Satisfiable: {result}")
if result:
    print(f"Example assignment: {solution}")
