# Programs for 1) Bubble Sort, 2) Selection Sort, and 3) Quick Sort
'''
4) Find the maximum value of a string in an array 

Example:
strs = ["abcd2", "1278", "asdfg12", "wertuuuu","0000"]

abcd2" contains both letters and digits → Length = 5

"1278" contains only digits → Numeric value = 1278

"asdfg12" contains both letters and digits → Length = 7

"wertuuuu" contains only letters → Length = 8

0000 contains only 0 so the value is 0

The maximum value among 5, 1278, 7, 8 and 0 is 1278.

Output: 1278
'''
'''
5) You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed,
the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected 
and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, 
return the maximum amount of money you can rob tonight without alerting the police.

Example 1:

Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.
Example 2:

Input: nums = [2,7,9,3,1]
Output: 12
Explanation: Rob house 1 (money = 2), rob house 3 (money = 9) and rob house 5 (money = 1).
Total amount you can rob = 2 + 9 + 1 = 12.
'''

# 1st Question
# Programs for Bubble Sort

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

# Taking input from the user
user_input = input("Enter numbers separated by spaces for Bubble Sort: ")
arr = list(map(int, user_input.split()))

# Sorting the array
sorted_arr = bubble_sort(arr)

print(f"Sorted array using Bubble Sort: {sorted_arr}")

# 2nd Question
# Programs for Selection Sort

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

# Taking input from the user
user_input = input("Enter numbers separated by spaces for Selection Sort: ")
arr = list(map(int, user_input.split()))

# Sorting the array
sorted_arr = selection_sort(arr)

print(f"Sorted array using Selection Sort: {sorted_arr}")


# 3rd Question
# Programs for Quick Sort

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Taking input from the user
user_input = input("Enter numbers separated by spaces for Quick Sort: ")
arr = list(map(int, user_input.split()))

# Sorting the array
sorted_arr = quick_sort(arr)

print(f"Sorted array using Quick Sort: {sorted_arr}")

# 4th Question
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


# 5th Question
def rob(nums):
    if not nums:
        return 0
    elif len(nums) == 1:
        return nums[0]
    
    # Initialize two variables to keep track of the maximum money
    prev_max = 0  # This will store the maximum amount up to the previous house
    curr_max = 0  # This will store the maximum amount up to the current house
    
    for num in nums:
        new_max = max(curr_max, prev_max + num)  # Rob current house or skip it
        prev_max = curr_max  # Update prev_max to be the previous current_max
        curr_max = new_max  # Update current_max to be the new calculated max
    
    return curr_max

# Taking input from the user
user_input = input("Enter the amount of money in each house (separated by spaces): ")
nums = list(map(int, user_input.split()))

# Getting the maximum amount of money we can rob
max_money = rob(nums)
print(f"The maximum amount of money you can rob is: {max_money}")