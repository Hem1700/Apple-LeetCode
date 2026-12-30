"""
LC 417. Pacific Atlantic Water Flow
Difficulty: Medium
Pattern: DFS from borders
LeetCode: https://leetcode.com/problems/pacific-atlantic-water-flow/

Cells where water can flow to BOTH oceans (top/left=Pacific, bottom/right=Atlantic).

Hint:
    DFS/BFS from each ocean's border; intersect the reachable sets.
"""
from typing import List


def pacific_atlantic(heights: List[List[int]]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    h = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    print(pacific_atlantic(h))
