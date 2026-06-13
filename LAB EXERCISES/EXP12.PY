def rob_linear(nums):
    prev1 = 0
    prev2 = 0

    for money in nums:
        current = max(prev1, prev2 + money)
        prev2 = prev1
        prev1 = current

    return prev1


def rob(nums):
    n = len(nums)

    if n == 1:
        return nums[0]

    # Either rob houses from 0 to n-2
    # or from 1 to n-1
    return max(
        rob_linear(nums[:-1]),
        rob_linear(nums[1:])
    )
print(rob([2, 3, 2]))     
print(rob([1, 2, 3, 1]))   
print(rob([1, 2, 3]))      