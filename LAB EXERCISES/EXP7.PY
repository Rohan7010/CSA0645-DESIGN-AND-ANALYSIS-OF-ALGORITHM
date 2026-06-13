def unique_elements(arr):
    seen = set()
    result = []

    for num in arr:
        if num not in seen:
            seen.add(num)
            result.append(num)

    return result
print(unique_elements([3,7,3,5,2,5,9,2]))
print(unique_elements([-1,2,-1,3,2,-2]))
print(unique_elements([1000000,999999,1000000]))