"""
LC 88. Merge Sorted Array
Difficulty: Easy
Pattern: Two pointers, fill from back
LeetCode: https://leetcode.com/problems/merge-sorted-array/

Merge nums2 into nums1 (which has size m+n with trailing zeros) in place.

Hint:
    Fill from the back so you never overwrite unread nums1 values.
"""
from typing import List


def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    # Your code here (modify nums1 in place)
    pass


if __name__ == "__main__":
    a = [1, 2, 3, 0, 0, 0]
    merge(a, 3, [2, 5, 6], 3)
    print(a)  # expected [1, 2, 2, 3, 5, 6]
