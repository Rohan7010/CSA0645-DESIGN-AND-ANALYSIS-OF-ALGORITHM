def subsets(nums):
    """Generate all subsets (power set)"""
    result = []
    
    def backtrack(start, combo):
        result.append(combo[:])
        
        for i in range(start, len(nums)):
            combo.append(nums[i])
            backtrack(i + 1, combo)
            combo.pop()
    
    backtrack(0, [])
    return result

print("Subset Generation (Power Set)")
print()

print("Test 1:")
nums1 = [1, 2, 3]
result1 = subsets(nums1)
print(f"Input: nums = {nums1}")
print(f"Output: {result1}")
print()

print("Test 2:")
nums2 = [0]
result2 = subsets(nums2)
print(f"Input: nums = {nums2}")
print(f"Output: {result2}")
