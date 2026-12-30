"""
LC 994. Rotting Oranges
Difficulty: Medium
Pattern: Multi-source BFS
LeetCode: https://leetcode.com/problems/rotting-oranges/

Grid of oranges (2 rotten, 1 fresh, 0 empty). Minutes until all fresh rot, or -1.

Hint:
    Multi-source BFS from every rotten cell at t=0.
"""
from typing import List


def oranges_rotting(grid: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]))  # expected 4
