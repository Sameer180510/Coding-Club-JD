# Take input from user and check wheteher a number is Palindrome or not
 
str=input("Enetr a sring: ")
if str == str[::-1]:
    print(str,"is palindrome")
else:
    print(str,"is not palindrome")