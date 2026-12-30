"""
LC 238. Product of Array Except Self
Difficulty: Medium
Pattern: Prefix + suffix pass
LeetCode: https://leetcode.com/problems/product-of-array-except-self/

Return arr where arr[i] = product of all nums except nums[i]. No division. O(n).

Hint:
    Left pass fills prefix products; right pass multiplies in suffix products.
"""
from typing import List


def product_except_self(nums: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(product_except_self([1, 2, 3, 4]))  # expected [24,12,8,6]
