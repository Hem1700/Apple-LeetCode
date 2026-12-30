"""
LC 240. Search a 2D Matrix II
Difficulty: Medium
Pattern: Staircase search
LeetCode: https://leetcode.com/problems/search-a-2d-matrix-ii/

Rows and cols sorted. Return True if target exists.

Hint:
    Start at top-right; go left on '>', down on '<'. O(m+n).
"""
from typing import List


def search_matrix_ii(matrix: List[List[int]], target: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    m = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
    print(search_matrix_ii(m, 5))  # expected True
    print(search_matrix_ii(m, 20)) # expected False
