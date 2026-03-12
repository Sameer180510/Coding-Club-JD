# Find the first non-repeating character in the string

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