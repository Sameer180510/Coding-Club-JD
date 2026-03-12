'''
You are given an array of integers nums, 
there is a sliding window of size k which is moving from the very left of the array to the very right. 
You can only see the k numbers in the window. Each time the sliding window moves right by one position.

Return the max sliding window.

Example 1:

Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
Explanation: 
Window position                Max
---------------               -----
[1  3  -1] -3  5  3  6  7         3
 1 [3  -1  -3] 5  3  6  7         3
 1  3 [-1  -3  5] 3  6  7    5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7
'''

from collections import deque

def max_sliding_window(nums, k):
    result = []
    window = deque()

    for i in range(len(nums)):
        # Remove elements from the window which are out of the current window
        if window and window[0] < i - k + 1:
            window.popleft()

        # Remove elements from the window that are less than the current element
        # since they will never be the maximum for future windows
        while window and nums[window[-1]] < nums[i]:
            window.pop()

        # Add the current element to the window
        window.append(i)

        # Once we've processed the first k elements, add the max of the window to the result
        if i >= k - 1:
            result.append(nums[window[0]])

    return result

# Taking input from the user
user_input = input("Enter the list of numbers separated by spaces: ")
nums = list(map(int, user_input.split()))
k = int(input("Enter the size of the sliding window: "))

# Finding and printing the maximum sliding window
result = max_sliding_window(nums, k)
print(f"The maximum sliding window is: {result}")
