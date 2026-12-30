"""
LC 54. Spiral Matrix
Difficulty: Medium
Pattern: Layer-by-layer
LeetCode: https://leetcode.com/problems/spiral-matrix/

Return matrix elements in spiral order.

Hint:
    Four pointers (top, bottom, left, right). Walk right, down, left, up; shrink bounds.
"""
from typing import List


def spiral_order(matrix: List[List[int]]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))  # expected [1,2,3,6,9,8,7,4,5]
