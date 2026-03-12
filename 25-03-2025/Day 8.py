# 1) Swapping first and last characters of a string

# 2) Find both the second largest and third largest elements in an array

# 1st Question
arr = input("Enter string: ")

# Converting string to list to manipulate it
temp = list(arr)

# Swapping the first and last elements
temp[0], temp[-1] = temp[-1], temp[0]

# Converting the list back to string
new_str = ''.join(temp)

# Printing the result
print(new_str)

# 2nd Question
def find_largest_elements(arr):
    if len(arr) < 3:
        return None, None  # Not enough elements to find 2nd and 3rd largest

    # Sort the array in descending order
    arr.sort(reverse=True)

    # Return the second and third largest elements
    second_largest = arr[1]
    third_largest = arr[2]

    return second_largest, third_largest


# Taking input from the user
user_input = input("Enter numbers separated by spaces: ")

# Converting the input string into a list of integers
arr = list(map(int, user_input.split()))

# Calling the function
second, third = find_largest_elements(arr)

if second is not None and third is not None:
    print(f"The second largest element is: {second}")
    print(f"The third largest element is: {third}")
else:
    print("Array must have at least 3 elements to find second and third largest.")