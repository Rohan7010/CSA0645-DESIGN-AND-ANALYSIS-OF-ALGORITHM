def find_kth_missing(arr, k):
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] - mid - 1 < k:
            left = mid + 1
        else:
            right = mid
    return left + k

print(find_kth_missing([2,3,4,7,11], 5)) 
print(find_kth_missing([1,2,3,4], 2)) 