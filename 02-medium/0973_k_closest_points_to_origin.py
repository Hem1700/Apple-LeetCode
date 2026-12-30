"""
LC 973. K Closest Points to Origin
Difficulty: Medium
Pattern: Max-heap / quickselect
LeetCode: https://leetcode.com/problems/k-closest-points-to-origin/

Return the k closest points to the origin.

Hint:
    Max-heap of size k by -(x^2+y^2), OR quickselect for O(n) average.
"""
from typing import List


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(k_closest([[1, 3], [-2, 2]], 1))  # expected [[-2, 2]]
