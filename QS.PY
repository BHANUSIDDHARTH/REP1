def quicksort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[0]  # You can choose other pivot strategies too
        less = [x for x in arr[1:] if x <= pivot]
        greater = [x for x in arr[1:] if x > pivot]
        return quicksort(less) + [pivot] + quicksort(greater)

# Example usage
my_array = [33, 10, 68, 19, 42, 7, 88]
sorted_array = quicksort(my_array)
print("Sorted array:", sorted_array)
