"""
LC 217. Contains Duplicate
Difficulty: Easy
Pattern: Hashset
LeetCode: https://leetcode.com/problems/contains-duplicate/

Return True if any value appears at least twice.

Hint:
    len(set(nums)) != len(nums). Or scan with a seen set.
"""
from typing import List


def contains_duplicate(nums: List[int]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))  # expected True
    print(contains_duplicate([1, 2, 3, 4]))  # expected False
