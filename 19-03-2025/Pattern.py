# Print following pattern
# 1)
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4

# 2)
# 1 
# 2 3
# 4 5 6 
# 7 8 9 10

# 3)
# 1 2 3 4
# 1 2 3
# 1 2
# 1 

# 4)
#       *   
#     * * * 
#   * * * * *
# * * * * * * * 

# 5)
#     *
#    * *
#   *   *
#  *     *
# *       *
#  *     *
#   *   *
#    * *
#     *

# 6)
#       1
#      1 1
#     1 2 1
#    1 3 3 1
#   1 4 6 4 1
#  1 5 10 10 5 1
# 1 6 15 20 15 6 1

print()
print("1st pattern")
def pattern1():
    for i in range(1, 5):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

pattern1()
print()

print("2nd pattern")
def pattern2():
    num = 1
    for i in range(1, 5):
        for j in range(i):
            print(num, end=" ")
            num += 1
        print()

pattern2()
print()

print("3rd pattern")
def pattern3():
    for i in range(4, 0, -1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

pattern3()
print()

print("4th pattern")
def pattern4():
    n = 4
    for i in range(1, n + 1):
        print(" " * (n - i), end="")  # spaces
        print("* " * (2 * i - 1))  # stars

pattern4()
print()

print("5th pattern")
def pattern5():
    n = 5  # Middle of the diamond
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        print("*" + " " * (2 * i - 3) + "*" if i > 1 else "*")
    for i in range(n - 1, 0, -1):
        print(" " * (n - i), end="")
        print("*" + " " * (2 * i - 3) + "*" if i > 1 else "*")
pattern5()
print()

print("6th pattern")
def pattern6(n):
    for i in range(n):
        print(" " * (n - i - 1), end="")  # spaces for alignment
        num = 1
        for j in range(i + 1):
            print(num, end=" ")
            num = num * (i - j) // (j + 1)
        print()

pattern6(7)
