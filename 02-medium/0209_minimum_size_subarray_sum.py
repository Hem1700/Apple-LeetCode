"""
LC 209. Minimum Size Subarray Sum
Difficulty: Medium
Pattern: Sliding window
LeetCode: https://leetcode.com/problems/minimum-size-subarray-sum/

Smallest subarray length with sum >= target. 0 if none.

Hint:
    Expand right; shrink left while sum >= target; track min length.
"""
from typing import List


def min_sub_array_len(target: int, nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_sub_array_len(7, [2, 3, 1, 2, 4, 3]))  # expected 2
