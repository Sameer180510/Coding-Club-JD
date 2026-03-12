'''
 1) Find the maximum value of a string in an array 

Example:
strs = ["abcd2", "1278", "asdfg12", "wertuuuu","0000"]

abcd2" contains both letters and digits → Length = 5

"1278" contains only digits → Numeric value = 1278

"asdfg12" contains both letters and digits → Length = 7

"wertuuuu" contains only letters → Length = 8

0000 contains only 0 so the value is 0

The maximum value among 5, 1278, 7, 8 and 0 is 1278.

Output:

1278
'''

# Calculates the maximum value according to provided by user

def find_max_value(strs):
    max_value = 0
    
    for s in strs:
        # If the string contains only digits
        if s.isdigit():
            value = int(s)
        # If the string contains only letters
        elif s.isalpha():
            value = len(s)
        # If the string contains both letters and digits
        else:
            value = len(s)
        
        # Update the maximum value
        if value > max_value:
            max_value = value

    return max_value

# Taking input from the user
user_input = input("Enter strings separated by spaces: ")
strs = user_input.split()

# Finding and printing the maximum value
max_value = find_max_value(strs)
print(f"The maximum value is: {max_value}")
