# Create a 2d array and perform the sum of rows, columns, diagonal, and non diagonal numbers

import numpy as np

rows = int(input("\nEnter number of rows for 2D array: "))
cols = int(input("Enter number of columns for 2D array: "))

matrix = []
print("Enter elements row-wise:")

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

matrix = np.array(matrix)

# Sum of rows
row_sums = matrix.sum(axis=1)

# Sum of columns
col_sums = matrix.sum(axis=0)

# Sum of main diagonal
main_diag_sum = np.trace(matrix)

# Sum of anti-diagonal
anti_diag_sum = np.trace(np.fliplr(matrix))

# Sum of non-diagonal elements
total_sum = matrix.sum()
non_diag_sum = total_sum - main_diag_sum - anti_diag_sum

# Display results
print("\nMatrix:")
print(matrix)
print("\nRow Sums:", row_sums)
print("Column Sums:", col_sums)
print("Main Diagonal Sum:", main_diag_sum)
print("Anti-Diagonal Sum:", anti_diag_sum)
print("Non-Diagonal Sum:", non_diag_sum)