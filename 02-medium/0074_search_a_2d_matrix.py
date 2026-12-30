"""
LC 74. Search a 2D Matrix
Difficulty: Medium
Pattern: Treat as 1D sorted
LeetCode: https://leetcode.com/problems/search-a-2d-matrix/

Row-sorted and first-of-row > last-of-previous. Search target.

Hint:
    Binary search over i*n+j positions; translate index to (row, col).
"""
from typing import List


def search_matrix(matrix: List[List[int]], target: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    print(search_matrix(m, 3))   # expected True
    print(search_matrix(m, 13))  # expected False
