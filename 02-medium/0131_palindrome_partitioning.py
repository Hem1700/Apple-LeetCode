"""
LC 131. Palindrome Partitioning
Difficulty: Medium
Pattern: Backtracking
LeetCode: https://leetcode.com/problems/palindrome-partitioning/

All ways to partition s so every piece is a palindrome.

Hint:
    Backtrack over prefixes that are palindromes; recurse on the remainder.
"""
from typing import List


def partition(s: str) -> List[List[str]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(partition("aab"))  # expected [["a","a","b"],["aa","b"]]
