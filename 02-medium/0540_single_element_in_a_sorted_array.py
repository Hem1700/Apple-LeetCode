"""
LC 540. Single Element in a Sorted Array
Difficulty: Medium
Pattern: Binary search on pairs
LeetCode: https://leetcode.com/problems/single-element-in-a-sorted-array/

Sorted array, every element appears twice except one. Find it in O(log n).

Hint:
    Binary search: for each mid, the single element is on the side where the pair-pattern breaks.
"""
from typing import List


def single_non_duplicate(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(single_non_duplicate([1, 1, 2, 3, 3, 4, 4, 8, 8]))  # expected 2
