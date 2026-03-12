'''
1) Validating Parentheses in a String Using a Stack 
i.e. each opening parenthesis has a matching closing parenthesis in the correct order

2) Stack Implementation with Operations: Push, Pop, Display, Min/Max Value

3) Finding Next Greater Element for Each Item in an Array Using a Stack
'''

# 1st Question
def is_valid_parentheses(s: str) -> bool:
    # Stack to keep track of opening brackets
    stack = []
    
    # Dictionary to map closing brackets to corresponding opening ones
    bracket_map = {')': '(', '}': '{', ']': '['}
    
    # Traverse each character in the string
    for char in s:
        # If the character is a closing bracket
        if char in bracket_map:
            # Pop the topmost element from the stack, if stack is not empty
            top_element = stack.pop() if stack else '#'
            
            # Check if the popped element matches the corresponding opening bracket
            if bracket_map[char] != top_element:
                return False
        else:
            # If it's an opening bracket, push it to the stack
            stack.append(char)
    
    # If the stack is empty, all the opening brackets were matched
    return not stack

# Take input from the user
input_string = input("Enter a string of parentheses: ")

# Check if the string is valid
if is_valid_parentheses(input_string):
    print("Valid string of parentheses.")
else:
    print("Invalid string of parentheses.")


# 2nd Question
class Stack:
    def __init__(self, max_size=7):
        self.stack = []
        self.max_size = max_size
    
    def push(self, value):
        if len(self.stack) >= self.max_size:
            print("Stack Overflow! Cannot push more elements.")
        else:
            self.stack.append(value)
            print(f"Pushed {value}: {self.stack}")
    
    def pop(self):
        if not self.stack:
            print("Stack Underflow! No elements to pop.")
        else:
            popped_value = self.stack.pop()
            print(f"Popped {popped_value}: {self.stack}")
    
    def display(self):
        print(f"Current Stack: {self.stack}")
    
    def min_value(self):
        if self.stack:
            return min(self.stack)
        return None
    
    def max_value(self):
        if self.stack:
            return max(self.stack)
        return None

# Example usage
stack = Stack()

# Take user input for stack operations
while True:
    print("\nChoose an operation:")
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Min Value")
    print("5. Max Value")
    print("6. Exit")
    
    choice = input("Enter your choice (1/2/3/4/5/6): ")

    if choice == '1':
        value = int(input("Enter value to push: "))
        stack.push(value)
    
    elif choice == '2':
        stack.pop()
    
    elif choice == '3':
        stack.display()
    
    elif choice == '4':
        min_val = stack.min_value()
        if min_val is not None:
            print(f"Min Value: {min_val}")
        else:
            print("Stack is empty.")
    
    elif choice == '5':
        max_val = stack.max_value()
        if max_val is not None:
            print(f"Max Value: {max_val}")
        else:
            print("Stack is empty.")
    
    elif choice == '6':
        print("Exiting the program.")
        break
    
    else:
        print("Invalid choice! Please try again.")


# 3rd Question
def nextGreaterElement(arr):
    stack = []
    result = [-1] * len(arr)  # Initialize result array with -1

    # Traverse the array from right to left
    for i in range(len(arr) - 1, -1, -1):
        # Pop elements from the stack that are less than or equal to the current element
        while stack and stack[-1] <= arr[i]:
            stack.pop()

        # If the stack is not empty, the next greater element is at the top of the stack
        if stack:
            result[i] = stack[-1]

        # Push the current element onto the stack
        stack.append(arr[i])

    return result

# Take input from the user
arr = input("Enter the array of numbers (comma separated): ").split(',')

# Convert the input strings to integers
arr = [int(num.strip()) for num in arr]

# Call the nextGreaterElement function
result = nextGreaterElement(arr)

# Display the result in a readable format
print("\nInput Array: ", arr)
print("Next Greater Element for each element: ", result)