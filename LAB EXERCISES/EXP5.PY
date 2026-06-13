def find_max(arr):
    if not arr:
        return None

    maximum = arr[0]

    for num in arr:
        if num > maximum:
            maximum = num

    return maximum

# Test Cases
print(find_max([1, 2, 3, 4, 5]))      # 5
print(find_max([7, 7, 7, 7, 7]))      # 7
print(find_max([-10, 2, 3, -4, 5]))   # 5