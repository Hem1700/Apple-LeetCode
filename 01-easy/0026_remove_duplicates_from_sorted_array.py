"""
LC 26. Remove Duplicates from Sorted Array
Difficulty: Easy
Pattern: Read/write two pointers
LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array/

In-place, remove duplicates from a sorted array. Return new length k.

Hint:
    writer walks forward only when nums[reader] != nums[writer-1].
"""
from typing import List


def remove_duplicates(nums: List[int]) -> int:
    # Your code here (modify nums in place)
    pass


if __name__ == "__main__":
    a = [1, 1, 2]
    k = remove_duplicates(a)
    print(k, a[:k])  # expected 2 [1, 2]
