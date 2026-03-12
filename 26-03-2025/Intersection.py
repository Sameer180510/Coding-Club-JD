# find the intersection of two arrays, meaning it will return the elements that are present in both arrays.

def intersection(arr1, arr2):
    # Using list comprehension to find common elements between two arrays
    return [num for num in arr1 if num in arr2]

# Taking input from the user
arr1 = list(map(int, input("Enter the first array (separated by spaces): ").split()))
arr2 = list(map(int, input("Enter the second array (separated by spaces): ").split()))

# Finding the intersection
result = intersection(arr1, arr2)

# Displaying the result
print(f"The intersection of the two arrays is: {result}")