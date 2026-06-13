def subsets_with_element(nums, target_element):
    """Generate all subsets containing target_element"""
    result = []
    
    def backtrack(start, combo):
        if target_element in combo:
            result.append(combo[:])
        
        for i in range(start, len(nums)):
            combo.append(nums[i])
            backtrack(i + 1, combo)
            combo.pop()
    
    backtrack(0, [])
    return result

print("Subsets Containing Specific Element")
print()

print("Test 1:")
E = [2, 3, 4, 5]
x = 3
result1 = subsets_with_element(E, x)
print(f"E = {E}, x = {x}")
print(f"Subsets containing {x}: {result1}")
print()

print("Test 2:")
nums2 = [1, 2, 3]
result2 = subsets_with_element(nums2, 1)
print(f"Input: nums = {nums2}")
print(f"Subsets with element 1: {result2}")
