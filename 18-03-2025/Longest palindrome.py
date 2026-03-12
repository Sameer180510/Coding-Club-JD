'''
Question 1) Solve longest palindrome substring 
Example 1:
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
Example 2:
Input: s = "cbbd"
Output: "bb"
'''

def longest_palindrome(s: str) -> str: # s input hai aur colon (:) ke bad ka str bta rha hai ki s jo hai vo sirf string hogi
    def expand_around_center(left: int, right: int) -> str:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]

    longest = ""
    for i in range(len(s)):
        odd_palindrome = expand_around_center(i, i)  
        even_palindrome = expand_around_center(i, i + 1)  
        longest = max(longest, odd_palindrome, even_palindrome, key=len)
    
    return longest

s = input("Enter a string to find the longest palindromic substring: ")
print("Longest Palindromic Substring:", longest_palindrome(s))
