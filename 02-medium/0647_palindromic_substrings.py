"""
LC 647. Palindromic Substrings
Difficulty: Medium
Pattern: Expand around center
LeetCode: https://leetcode.com/problems/palindromic-substrings/

Count palindromic substrings in s.

Hint:
    For each center (odd and even), expand while chars match; count expansions.
"""
def count_substrings(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(count_substrings("abc"))    # expected 3
    print(count_substrings("aaa"))    # expected 6
