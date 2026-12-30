"""
LC 300. Longest Increasing Subsequence
Difficulty: Medium
Pattern: Patience sort / binary search
LeetCode: https://leetcode.com/problems/longest-increasing-subsequence/

Return length of the longest STRICTLY increasing subsequence. O(n log n).

Hint:
    Maintain tails[]; for each x, bisect_left in tails and replace/append.
"""
from typing import List


def length_of_lis(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))  # expected 4
