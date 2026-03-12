# Finding Next Greater Element for Each Item in an Array Using a Stack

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