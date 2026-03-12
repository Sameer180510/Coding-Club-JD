# create an array of 10 elements
# 1) Find max and min element
# 2) Find odd and even number
# 3) Odd number sum and even number sum

# create an array of 10 elements
arr = [18,7,45,63,10,8,56,93,69,33]
print("Array is ",arr)

# 1) Find max and min element
print("Maximum element is:",max(arr))
print("Minimum element is:",min(arr))

# 2) Find odd and  even number
odd_numbers = [num for num in arr if num % 2 != 0]
even_numbers = [num for num in arr if num % 2 == 0]

print("Odd numbers are:",odd_numbers)
print("Even numbers are:",even_numbers)

# 3) Odd number sum and even number sum
print("Odd numbers are ",odd_numbers,"and there sum is:",sum(odd_numbers))
print("Even numbers are ",even_numbers,"and there sum is:",sum(even_numbers))