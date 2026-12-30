"""
LC 542. 01 Matrix
Difficulty: Medium
Pattern: Multi-source BFS
LeetCode: https://leetcode.com/problems/01-matrix/

For each cell, distance to nearest 0.

Hint:
    BFS from all 0s simultaneously (queue starts with every 0 at distance 0).
"""
from typing import List


def update_matrix(mat: List[List[int]]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(update_matrix([[0, 0, 0], [0, 1, 0], [1, 1, 1]]))  # expected [[0,0,0],[0,1,0],[1,2,1]]
