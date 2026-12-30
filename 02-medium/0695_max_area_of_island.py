"""
LC 695. Max Area of Island
Difficulty: Medium
Pattern: DFS/BFS
LeetCode: https://leetcode.com/problems/max-area-of-island/

Return the area of the largest island of 1s.

Hint:
    DFS each unvisited '1', return its size; track max.
"""
from typing import List


def max_area_of_island(grid: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    g = [[0,0,1,0,0,0,0,1,0,0,0,0,0],
         [0,0,0,0,0,0,0,1,1,1,0,0,0],
         [0,1,1,0,1,0,0,0,0,0,0,0,0],
         [0,1,0,0,1,1,0,0,1,0,1,0,0],
         [0,1,0,0,1,1,0,0,1,1,1,0,0],
         [0,0,0,0,0,0,0,0,0,0,1,0,0],
         [0,0,0,0,0,0,0,1,1,1,0,0,0],
         [0,0,0,0,0,0,0,1,1,0,0,0,0]]
    print(max_area_of_island(g))  # expected 6
