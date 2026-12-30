"""
LC 34. Find First and Last Position
Difficulty: Medium
Pattern: Boundary binary search
LeetCode: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Return [first_index, last_index] of target in a sorted array, or [-1, -1].

Hint:
    Two binary searches: leftmost and rightmost.
"""
from typing import List


def search_range(nums: List[int], target: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(search_range([5, 7, 7, 8, 8, 10], 8))  # expected [3, 4]
    print(search_range([5, 7, 7, 8, 8, 10], 6))  # expected [-1, -1]
