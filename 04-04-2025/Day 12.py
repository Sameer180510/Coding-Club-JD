# 1) Find the longest sequence of consecutive elements

# 2) First element should not be repeated in list

# 3)

# 1st Question
def longest_consecutive(nums):
    if not nums:
        return 0

    nums = set(nums)  # Convert to a set to remove duplicates and allow for O(1) lookups
    longest = 0

    for num in nums:
        # Only start a sequence if num-1 is not in the set (ensures we start at the beginning of a sequence)
        if num - 1 not in nums:
            current_num = num
            current_streak = 1

            # Keep incrementing current_num to find the length of the current sequence
            while current_num + 1 in nums:
                current_num += 1
                current_streak += 1

            longest = max(longest, current_streak)

    return longest

# Taking input from the user
user_input = input("Enter a list of numbers separated by spaces: ")
nums = list(map(int, user_input.split()))

# Finding and printing the longest sequence of consecutive elements
result = longest_consecutive(nums)
print(f"The longest sequence of consecutive elements is: {result}")


# 2nd Question
def remove_first_element_repeats(nums):
    if not nums:
        return nums
    
    # Get the first element of the list
    first_element = nums[0]
    
    # Remove all instances of the first element from the list
    nums = [num for num in nums if num != first_element]
    
    # Add the first element back at the beginning
    nums.insert(0, first_element)
    
    return nums

# Taking input from the user
user_input = input("Enter a list of numbers separated by spaces: ")
nums = list(map(int, user_input.split()))

# Removing repeated first element and printing the result
result = remove_first_element_repeats(nums)
print(f"The list after removing repeated first element: {result}")

# 3rd Question