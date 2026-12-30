"""
LC 448. Find All Numbers Disappeared in an Array
Difficulty: Easy
Pattern: Index marking
LeetCode: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/

nums has values in [1, n]. Return the numbers that don't appear.

Hint:
    Mark index abs(n)-1 by negating nums[]. Then indices that are still positive are missing numbers.
"""
from typing import List


def find_disappeared_numbers(nums: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_disappeared_numbers([4, 3, 2, 7, 8, 2, 3, 1]))  # expected [5, 6]
