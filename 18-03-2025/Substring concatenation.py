'''
Question 3) substring  with concatenation of all strings/words concatenated string is a string ,
that exactly contains all the strings of any permutation of words concatenated.
For example, if words = ["ab","cd","ef"] 
then "abcdef", "abefcd", "cdabef", "cdefab", "efabcd", and "efcdab" are all concatenated strings.
"acdbef" is not a concatenated string because it is not the concatenation of any permutation of words.
Return an array of the starting indices of all the concatenated substrings in s. You can return the answer in any order.
'''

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