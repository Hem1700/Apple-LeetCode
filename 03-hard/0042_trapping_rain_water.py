"""
LC 42. Trapping Rain Water
Difficulty: Hard
Pattern: Two pointers with running max
LeetCode: https://leetcode.com/problems/trapping-rain-water/

Given heights, compute trapped water.

Hint:
    Two pointers; track left_max and right_max; move the shorter side and accumulate water.
"""
from typing import List


def trap(height: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # expected 6
