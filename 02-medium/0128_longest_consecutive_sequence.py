"""
LC 128. Longest Consecutive Sequence
Difficulty: Medium
Pattern: Hashset + skip starts
LeetCode: https://leetcode.com/problems/longest-consecutive-sequence/

Longest run of consecutive integers. O(n).

Hint:
    Set of nums; start a run only from values with no predecessor in set.
"""
from typing import List


def longest_consecutive(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_consecutive([100, 4, 200, 1, 3, 2]))  # expected 4
