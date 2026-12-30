"""
LC 704. Binary Search
Difficulty: Easy
Pattern: Classic binary search
LeetCode: https://leetcode.com/problems/binary-search/

Index of target in sorted array, or -1.

Hint:
    lo=0, hi=n-1; while lo<=hi: mid; compare; adjust.
"""
from typing import List


def search(nums: List[int], target: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(search([-1, 0, 3, 5, 9, 12], 9))  # expected 4
    print(search([-1, 0, 3, 5, 9, 12], 2))  # expected -1
