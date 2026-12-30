"""
LC 5. Longest Palindromic Substring
Difficulty: Medium
Pattern: Expand around center
LeetCode: https://leetcode.com/problems/longest-palindromic-substring/

Return the longest palindromic substring of s.

Hint:
    For each index, expand around center (two cases: odd and even length). Track best.
"""
def longest_palindrome(s: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_palindrome("babad"))  # expected "bab" or "aba"
    print(longest_palindrome("cbbd"))   # expected "bb"
