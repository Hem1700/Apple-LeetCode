"""
LC 66. Plus One
Difficulty: Easy
Pattern: Digit arithmetic with carry
LeetCode: https://leetcode.com/problems/plus-one/

Given digits of a non-negative integer, add one and return the digits.

Hint:
    Walk right-to-left: bump the first non-9, zero the trailing 9s. If all 9s, prepend 1.
"""
from typing import List


def plus_one(digits: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(plus_one([1, 2, 3]))  # expected [1, 2, 4]
    print(plus_one([9, 9, 9]))  # expected [1, 0, 0, 0]
