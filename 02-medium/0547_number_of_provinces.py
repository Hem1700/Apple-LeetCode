"""
LC 547. Number of Provinces
Difficulty: Medium
Pattern: Union-find / DFS
LeetCode: https://leetcode.com/problems/number-of-provinces/

Given adjacency matrix of cities; count connected components.

Hint:
    DFS each unvisited node, incrementing count; or union-find.
"""
from typing import List


def find_circle_num(is_connected: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]))  # expected 2
