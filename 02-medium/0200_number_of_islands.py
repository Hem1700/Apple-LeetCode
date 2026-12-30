"""
LC 200. Number of Islands
Difficulty: Medium
Pattern: DFS/BFS on grid
LeetCode: https://leetcode.com/problems/number-of-islands/

Count islands of '1's (4-connected) in a grid.

Hint:
    On each '1', DFS/BFS flood-fill it to '0'; count how many times you start.
"""
from typing import List


def num_islands(grid: List[List[str]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    g = [["1","1","0","0","0"],
         ["1","1","0","0","0"],
         ["0","0","1","0","0"],
         ["0","0","0","1","1"]]
    print(num_islands(g))  # expected 3
