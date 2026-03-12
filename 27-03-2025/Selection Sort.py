# Programs for Selection Sort

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

# Taking input from the user
user_input = input("Enter numbers separated by spaces for Selection Sort: ")
arr = list(map(int, user_input.split()))

# Sorting the array
sorted_arr = selection_sort(arr)

print(f"Sorted array using Selection Sort: {sorted_arr}")
