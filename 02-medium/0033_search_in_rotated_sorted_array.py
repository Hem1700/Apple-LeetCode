"""
LC 33. Search in Rotated Sorted Array
Difficulty: Medium
Pattern: Modified binary search
LeetCode: https://leetcode.com/problems/search-in-rotated-sorted-array/

Rotated sorted array (no duplicates). Return index of target, or -1.

Hint:
    Binary search. Figure out which half is sorted, then decide which half to search.
"""
from typing import List


def search(nums: List[int], target: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(search([4, 5, 6, 7, 0, 1, 2], 0))  # expected 4
    print(search([4, 5, 6, 7, 0, 1, 2], 3))  # expected -1
