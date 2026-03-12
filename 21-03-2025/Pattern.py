# Print following pattern
# 1)
#    A
#   A B
#  A B C
# A B C D

# 2)
#     A
#    B B
#   C C C
#  D D D D
# E E E E E

# 3)
#       1
#     2 3 2
#   3 4 5 4 3
# 4 5 6 7 6 5 4 



print()
print("1st pattern")
def pattern1():
    for i in range(1, 5):
        print(" " * (4 - i), end="")  # spaces
        for j in range(1, i + 1):
            print(chr(64 + j), end=" ")  # Print characters starting from A
        print()

pattern1()
print()
 
print("2nd pattern")
def pattern2():
    for i in range(1, 6):
        print(" " * (5 - i), end="")  # spaces
        for j in range(i):
            print(chr(64 + i), end=" ")  # Print the same character (A, B, C, ...)
        print()

pattern2()
print()

print("3rd pattern")
def pattern3():
    n = 4
    for i in range(1, n + 1):
        print(" " * (n - i), end="")  # spaces
        num = i
        for j in range(1, 2 * i):  # We need to print 2 * i - 1 numbers
            print(num, end=" ")
            if j < i:
                num += 1
            else:
                num -= 1
        print()

pattern3()
