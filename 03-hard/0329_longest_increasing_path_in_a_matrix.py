"""
LC 329. Longest Increasing Path in a Matrix
Difficulty: Hard
Pattern: DFS + memo
LeetCode: https://leetcode.com/problems/longest-increasing-path-in-a-matrix/

Longest strictly increasing path in a matrix (4 directions).

Hint:
    DFS from every cell with memo on best path from that cell.
"""
from typing import List


def longest_increasing_path(matrix: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_increasing_path([[9, 9, 4], [6, 6, 8], [2, 1, 1]]))  # expected 4
