"""
LC 64. Minimum Path Sum
Difficulty: Medium
Pattern: DP
LeetCode: https://leetcode.com/problems/minimum-path-sum/

Grid of non-negative ints; min sum from top-left to bottom-right (right/down only).

Hint:
    dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1]).
"""
from typing import List


def min_path_sum(grid: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))  # expected 7
