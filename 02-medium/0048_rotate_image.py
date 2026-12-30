"""
LC 48. Rotate Image
Difficulty: Medium
Pattern: Transpose + reverse
LeetCode: https://leetcode.com/problems/rotate-image/

Rotate an n x n matrix 90 degrees clockwise, in place.

Hint:
    Transpose (swap across the diagonal), then reverse each row.
"""
from typing import List


def rotate(matrix: List[List[int]]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    rotate(m)
    print(m)  # expected [[7,4,1],[8,5,2],[9,6,3]]
