"""
LC 221. Maximal Square
Difficulty: Medium
Pattern: DP
LeetCode: https://leetcode.com/problems/maximal-square/

Largest square of '1's in a binary matrix; return its area.

Hint:
    dp[i][j] = min(dp[i-1][j-1], dp[i-1][j], dp[i][j-1]) + 1 if cell is '1'.
"""
from typing import List


def maximal_square(matrix: List[List[str]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    m = [["1","0","1","0","0"],
         ["1","0","1","1","1"],
         ["1","1","1","1","1"],
         ["1","0","0","1","0"]]
    print(maximal_square(m))  # expected 4
