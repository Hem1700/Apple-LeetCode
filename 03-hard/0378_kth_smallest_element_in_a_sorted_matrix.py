"""
LC 378. Kth Smallest in Sorted Matrix
Difficulty: Hard
Pattern: Binary search on value
LeetCode: https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/

Matrix sorted rows and columns. Find k-th smallest. O(n log(max-min)).

Hint:
    Binary search over value range; count how many <= mid using sorted-row property.
"""
from typing import List


def kth_smallest_matrix(matrix: List[List[int]], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(kth_smallest_matrix([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8))  # expected 13
