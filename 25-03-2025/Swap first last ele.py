# Swapping first and last characters of a string
arr = input("Enter string: ")

# Converting string to list to manipulate it
temp = list(arr)

# Swapping the first and last elements
temp[0], temp[-1] = temp[-1], temp[0]

# Converting the list back to string
new_str = ''.join(temp)

# Printing the result
print(new_str)