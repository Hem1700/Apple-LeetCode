"""
LC 164. Maximum Gap
Difficulty: Hard
Pattern: Bucket sort
LeetCode: https://leetcode.com/problems/maximum-gap/

Max gap between successive elements in sorted order. O(n).

Hint:
    Bucket size = (max-min)/(n-1); the max gap spans buckets, not within.
"""
from typing import List


def maximum_gap(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(maximum_gap([3, 6, 9, 1]))  # expected 3
