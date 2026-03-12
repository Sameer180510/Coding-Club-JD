'''
2) You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed,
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