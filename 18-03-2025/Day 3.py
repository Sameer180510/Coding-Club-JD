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

'''
Question 2) Longest Substring Without Repeating Characters
Given a string s, find the length of the longest substring without duplicate characters.
Example 1:
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.
Example 2:
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
Example 3:
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
'''

'''
Question 3) substring  with concatenation of all strings/words concatenated string is a string 
            that exactly contains all the strings of any permutation of words concatenated.
For example, if words = ["ab","cd","ef"], then "abcdef", "abefcd", "cdabef", "cdefab", "efabcd", and "efcdab" are all concatenated strings.
"acdbef" is not a concatenated string because it is not the concatenation of any permutation of words.
Return an array of the starting indices of all the concatenated substrings in s. You can return the answer in any order.
'''

# 1st Question 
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


# 2nd Question
def length_of_longest_substring(s: str) -> (int, str):
    char_set = set()
    left = 0
    max_length = 0
    longest_substring = ""

    for right in range(len(s)):
        # If s[right] is already in the set, we move the left pointer
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        # Add the current character to the set
        char_set.add(s[right])
        
        # Check if the current substring is the longest so far
        if right - left + 1 > max_length:
            max_length = right - left + 1
            longest_substring = s[left:right+1]

    return max_length, longest_substring

s = input("Enter a string to find the longest substring without repeating characters: ")
length, substring = length_of_longest_substring(s)
print("Length of Longest Substring Without Repeating Characters:", length)
print("Longest Substring Without Repeating Characters:", substring)


# 3rd Question
from collections import Counter

def findSubstring(s: str, words: list) -> list:
    word_len = len(words[0])
    word_count = len(words)
    word_map = Counter(words)
    result = []

    for i in range(word_len):
        left = i
        right = i
        current_map = Counter()
        while right + word_len <= len(s):
            word = s[right:right + word_len]
            right += word_len

            if word in word_map:
                current_map[word] += 1
                while current_map[word] > word_map[word]:
                    left_word = s[left:left + word_len]
                    left += word_len
                    current_map[left_word] -= 1
                if right - left == word_len * word_count:
                    result.append(left)
            else:
                current_map.clear()
                left = right

    return result

# Take input from the user
s = input("Enter a string to find concatenated substrings: ")
words_input = input("Enter words separated by space: ").split()
print("Starting indices of concatenated substrings:", findSubstring(s, words_input))