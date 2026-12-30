"""
LC 35. Search Insert Position
Difficulty: Easy
Pattern: Binary search (leftmost)
LeetCode: https://leetcode.com/problems/search-insert-position/

Return index of target in sorted nums, or the index where it should be inserted.

Hint:
    Standard lower_bound binary search.
"""
from typing import List


def search_insert(nums: List[int], target: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(search_insert([1, 3, 5, 6], 5))  # expected 2
    print(search_insert([1, 3, 5, 6], 2))  # expected 1
    print(search_insert([1, 3, 5, 6], 7))  # expected 4
