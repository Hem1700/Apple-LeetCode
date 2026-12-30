"""
LC 136. Single Number
Difficulty: Easy
Pattern: XOR cancellation
LeetCode: https://leetcode.com/problems/single-number/

Every element appears twice except one. Return the one.

Hint:
    XOR all elements. a ^ a = 0, 0 ^ x = x, so pairs cancel and the loner remains.
"""
from typing import List


def single_number(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(single_number([2, 2, 1]))        # expected 1
    print(single_number([4, 1, 2, 1, 2]))  # expected 4
