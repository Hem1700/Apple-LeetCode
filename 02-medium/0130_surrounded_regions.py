"""
LC 130. Surrounded Regions
Difficulty: Medium
Pattern: Border DFS + flip
LeetCode: https://leetcode.com/problems/surrounded-regions/

Capture all 'O's completely surrounded by 'X'. In place.

Hint:
    Mark border-connected 'O's as safe (e.g. '#'). Then flip remaining 'O' -> 'X', '#' -> 'O'.
"""
from typing import List


def solve_surrounded(board: List[List[str]]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    b = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
    solve_surrounded(b)
    print(b)
