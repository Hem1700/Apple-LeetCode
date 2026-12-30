"""
LC 312. Burst Balloons
Difficulty: Hard
Pattern: Interval DP
LeetCode: https://leetcode.com/problems/burst-balloons/

Max coins burning balloons. Coin = left*cur*right at moment of burst.

Hint:
    DP on intervals: dp[i][j] = max over k in (i, j) of dp[i][k]+dp[k][j]+nums[i]*nums[k]*nums[j]. Pad with 1s.
"""
from typing import List


def max_coins(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_coins([3, 1, 5, 8]))  # expected 167
