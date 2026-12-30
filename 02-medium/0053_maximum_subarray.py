"""
LC 53. Maximum Subarray
Difficulty: Medium
Pattern: Kadane's
LeetCode: https://leetcode.com/problems/maximum-subarray/

Find the contiguous subarray with the largest sum.

Hint:
    cur = max(x, cur + x); best = max(best, cur).
"""
from typing import List


def max_subarray(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # expected 6
