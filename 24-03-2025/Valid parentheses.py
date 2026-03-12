'''
Validating Parentheses in a String Using a Stack 
i.e. each opening parenthesis has a matching closing parenthesis in the correct order
'''
def is_valid_parentheses(s: str) -> bool:
    stack = []
    bracket_map = {')': '(', '}': '{', ']': '['}
    
    # Traverse each character in the string
    for char in s:
        # If it's a closing bracket
        if char in bracket_map:
            # Pop from stack if not empty, or set to a dummy value '#' if stack is empty
            top_element = stack.pop() if stack else '#'
            
            # Check if the top element matches the corresponding opening bracket
            if bracket_map[char] != top_element:
                return False
        # If it's an opening bracket, push it to the stack
        else:
            stack.append(char)
    
    # If the stack is empty, all the brackets were matched
    return not stack

# Take input from the user
input_string = input("Enter a string of parentheses: ")

# Validate and print result
if is_valid_parentheses(input_string):
    print("Valid string of parentheses.")
else:
    print("Invalid string of parentheses.")
