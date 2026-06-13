def find_paths(m, n, N, start_row, start_col):
    MOD = 10**9 + 7
    dp = [[0] * n for _ in range(m)]
    dp[start_row][start_col] = 1
    result = 0
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for _ in range(N):
        temp = [[0] * n for _ in range(m)]

        for r in range(m):
            for c in range(n):
                if dp[r][c] > 0:
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc

                        if 0 <= nr < m and 0 <= nc < n:
                            temp[nr][nc] += dp[r][c]
                        else:
                            result += dp[r][c]

        dp = temp
    return result % MOD
print(find_paths(2, 2, 2, 0, 0))   
print(find_paths(1, 3, 3, 0, 1))   