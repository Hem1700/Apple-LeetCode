"""
LC 273. Integer to English Words
Difficulty: Hard
Pattern: Chunking
LeetCode: https://leetcode.com/problems/integer-to-english-words/

Convert a non-negative integer to English words (thousand/million/billion grouping).

Hint:
    Split into 3-digit groups; recursive helper for 0-999; append scale word.
"""
def number_to_words(num: int) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(number_to_words(123))        # expected "One Hundred Twenty Three"
    print(number_to_words(12345))      # expected "Twelve Thousand Three Hundred Forty Five"
    print(number_to_words(1234567))    # expected "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
