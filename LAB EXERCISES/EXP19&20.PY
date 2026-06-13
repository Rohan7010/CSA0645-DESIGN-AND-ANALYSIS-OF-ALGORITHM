def bubble_sort_optimized(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped: 
            break
    return arr

print(bubble_sort_optimized([64, 25, 12, 22, 11])) 
print(bubble_sort_optimized([29, 10, 14, 37, 13])) 
print(bubble_sort_optimized([3, 5, 2, 1, 4])) 
print(bubble_sort_optimized([1, 2, 3, 4, 5])) 
print(bubble_sort_optimized([5, 4, 3, 2, 1])) 