"""
LC 73. Set Matrix Zeroes
Difficulty: Medium
Pattern: Use first row/col as markers
LeetCode: https://leetcode.com/problems/set-matrix-zeroes/

If a cell is 0, zero its entire row and column. In place, O(1) extra space.

Hint:
    Use first row and column as marker arrays; handle the two origin flags separately.
"""
from typing import List


def set_zeroes(matrix: List[List[int]]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    set_zeroes(m)
    print(m)  # expected [[1,0,1],[0,0,0],[1,0,1]]
