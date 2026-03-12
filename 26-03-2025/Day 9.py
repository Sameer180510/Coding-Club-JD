# 1) find the intersection of two arrays, meaning it will return the elements that are present in both arrays.

# 2) Find the first non-repeating character in the string

# 1st Question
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


# 2nd Question 
def first_not_repeating(string):
    # Create a dictionary to store the frequency of each character
    freq = {}

    # Count the frequency of each character in the string
    for char in string:
        freq[char] = freq.get(char, 0) + 1

    # Find the first character with a frequency of 1
    for char in string:
        if freq[char] == 1:
            return char

    # If no non-repeating character is found, return None
    return None

# Take input from the user
user_input = input("Enter a string: ")

# Find and print the first non-repeating character
result = first_not_repeating(user_input)
if result:
    print(f"The first non-repeating character is: {result}")
else:
    print("There is no non-repeating character.")