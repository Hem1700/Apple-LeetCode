"""
LC 62. Unique Paths
Difficulty: Medium
Pattern: DP (combinatorics)
LeetCode: https://leetcode.com/problems/unique-paths/

m x n grid, start top-left, end bottom-right. Only right/down moves. How many paths?

Hint:
    dp[i][j] = dp[i-1][j] + dp[i][j-1]. Or C(m+n-2, m-1).
"""
def unique_paths(m: int, n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(unique_paths(3, 7))  # expected 28
