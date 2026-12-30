"""
LC 198. House Robber
Difficulty: Easy
Pattern: DP
LeetCode: https://leetcode.com/problems/house-robber/

Rob houses in a row; can't rob two adjacent. Maximize total.

Hint:
    dp[i] = max(dp[i-1], dp[i-2] + nums[i]). Roll two variables.
"""
from typing import List


def rob(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(rob([1, 2, 3, 1]))     # expected 4
    print(rob([2, 7, 9, 3, 1]))  # expected 12
