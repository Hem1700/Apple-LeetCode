"""
LC 14. Longest Common Prefix
Difficulty: Easy
Pattern: Vertical scan
LeetCode: https://leetcode.com/problems/longest-common-prefix/

Find the longest common prefix among an array of strings.

Hint:
    Scan column by column; stop at first mismatch or end of a string.
"""
from typing import List


def longest_common_prefix(strs: List[str]) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_common_prefix(["flower", "flow", "flight"]))   # expected "fl"
    print(longest_common_prefix(["dog", "racecar", "car"]))      # expected ""
