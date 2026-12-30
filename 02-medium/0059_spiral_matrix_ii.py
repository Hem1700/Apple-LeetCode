"""
LC 59. Spiral Matrix II
Difficulty: Medium
Pattern: Layer-by-layer build
LeetCode: https://leetcode.com/problems/spiral-matrix-ii/

Fill an n x n matrix with 1..n^2 in spiral order.

Hint:
    Four pointers; write while filling each side; shrink.
"""
from typing import List


def generate_matrix(n: int) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(generate_matrix(3))  # expected [[1,2,3],[8,9,4],[7,6,5]]
