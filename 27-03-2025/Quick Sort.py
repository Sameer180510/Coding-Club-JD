# Programs for Quick Sort

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Taking input from the user
user_input = input("Enter numbers separated by spaces for Quick Sort: ")
arr = list(map(int, user_input.split()))

# Sorting the array
sorted_arr = quick_sort(arr)

print(f"Sorted array using Quick Sort: {sorted_arr}")