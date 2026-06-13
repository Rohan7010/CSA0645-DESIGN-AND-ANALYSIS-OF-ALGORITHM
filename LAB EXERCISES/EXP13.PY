def climb_stairs(n):
    if n <= 2:
        return n
    one_before = 2 
    two_before = 1 
    for i in range(3, n + 1):
        current = one_before + two_before
        two_before = one_before
        one_before = current
    return one_before
print(climb_stairs(4)) # Output: 5
print(climb_stairs(3)) # Output: 3