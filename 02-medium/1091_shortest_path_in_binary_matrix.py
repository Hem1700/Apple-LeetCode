"""
LC 1091. Shortest Path in Binary Matrix
Difficulty: Medium
Pattern: BFS 8-directional
LeetCode: https://leetcode.com/problems/shortest-path-in-binary-matrix/

Shortest path from (0,0) to (n-1,n-1) through 0-cells, 8 directions.

Hint:
    BFS with 8 moves; track distance.
"""
from typing import List


def shortest_path_binary_matrix(grid: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(shortest_path_binary_matrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]))  # expected 4
