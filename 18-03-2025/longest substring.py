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
