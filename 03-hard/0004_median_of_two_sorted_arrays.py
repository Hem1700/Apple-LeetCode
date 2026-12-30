"""
LC 4. Median of Two Sorted Arrays
Difficulty: Hard
Pattern: Binary search on partition
LeetCode: https://leetcode.com/problems/median-of-two-sorted-arrays/

Return the median of the combined sorted arrays in O(log(min(m, n))).

Hint:
    Binary search the partition in the smaller array so that left_half and right_half balance.
"""
from typing import List


def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_median_sorted_arrays([1, 3], [2]))      # expected 2.0
    print(find_median_sorted_arrays([1, 2], [3, 4]))   # expected 2.5
