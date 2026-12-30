"""
LC 153. Find Minimum in Rotated Sorted Array
Difficulty: Medium
Pattern: Binary search
LeetCode: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Return the minimum of a rotated sorted array (no duplicates).

Hint:
    Binary search; compare mid with right. If nums[mid] > nums[right], min is in right half.
"""
from typing import List


def find_min(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_min([3, 4, 5, 1, 2]))      # expected 1
    print(find_min([4, 5, 6, 7, 0, 1, 2]))  # expected 0
