"""
LC 11. Container With Most Water
Difficulty: Medium
Pattern: Two pointers
LeetCode: https://leetcode.com/problems/container-with-most-water/

Given heights[], find two lines that form the largest water container.

Hint:
    Opposite-end pointers; area = (right-left) * min(h[left], h[right]). Move the shorter side inward.
"""
from typing import List


def max_area(heights: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # expected 49
