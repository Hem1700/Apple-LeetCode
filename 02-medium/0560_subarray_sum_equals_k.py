"""
LC 560. Subarray Sum Equals K
Difficulty: Medium
Pattern: Prefix sum + hashmap
LeetCode: https://leetcode.com/problems/subarray-sum-equals-k/

Count contiguous subarrays with sum equal to k.

Hint:
    Keep a hashmap of prefix_sum -> count. For each prefix p, add counts of (p - k).
"""
from typing import List


def subarray_sum(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(subarray_sum([1, 1, 1], 2))        # expected 2
    print(subarray_sum([1, 2, 3], 3))        # expected 2
