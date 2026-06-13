def champagne_tower(poured, query_row, query_glass):

    dp = [[0.0] * (r + 1) for r in range(query_row + 1)]
    dp[0][0] = poured
    
    for r in range(query_row):
        for c in range(r + 1):
            if dp[r][c] > 1.0:
                excess = dp[r][c] - 1.0
                dp[r][c] = 1.0
                
                dp[r + 1][c] += excess / 2.0
                dp[r + 1][c + 1] += excess / 2.0
    
    return min(1.0, dp[query_row][query_glass])

print(champagne_tower(1, 1, 1)) # Output: 0.0
print(champagne_tower(2, 1, 1)) # Output: 0.5
print(champagne_tower(100000009, 33, 17)) # Output: 1.0