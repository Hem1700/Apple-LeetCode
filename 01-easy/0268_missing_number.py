"""
LC 268. Missing Number
Difficulty: Easy
Pattern: Sum formula / XOR
LeetCode: https://leetcode.com/problems/missing-number/

nums has n distinct numbers in [0, n]. Return the missing one.

Hint:
    Return n*(n+1)//2 - sum(nums). Or XOR trick.
"""
from typing import List


def missing_number(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(missing_number([3, 0, 1]))                 # expected 2
    print(missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]))  # expected 8
