# First element should not be repeated in list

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