"""
LC 152. Maximum Product Subarray
Difficulty: Medium
Pattern: Track min and max
LeetCode: https://leetcode.com/problems/maximum-product-subarray/

Contiguous subarray with the largest product.

Hint:
    Track running max and min (negatives flip signs). cur_max = max(x, x*prev_max, x*prev_min).
"""
from typing import List


def max_product(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_product([2, 3, -2, 4]))   # expected 6
    print(max_product([-2, 0, -1]))     # expected 0
