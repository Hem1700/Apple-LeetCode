"""
LC 438. Find All Anagrams in a String
Difficulty: Medium
Pattern: Sliding window counter
LeetCode: https://leetcode.com/problems/find-all-anagrams-in-a-string/

Start indices of all anagrams of p in s.

Hint:
    Fixed window of len(p); compare rolling counter to p's counter.
"""
from typing import List


def find_anagrams(s: str, p: str) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_anagrams("cbaebabacd", "abc"))  # expected [0, 6]
