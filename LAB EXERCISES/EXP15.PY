def large_group_positions(s):
    res = []
    n = len(s)
    i = 0
    while i < n:
        start = i
        while i < n and s[i] == s[start]:
            i += 1
        end = i - 1
        
        if end - start + 1 >= 3:
            res.append([start, end])
    
    return res
print(large_group_positions("abbxxxxzzy")) # Output: [[3, 6]]
print(large_group_positions("abc")) # Output: []
print(large_group_positions("abcdddeeeeaabbbcd")) # Output: [[3, 5], [6, 9], [12, 14]]