"""
LC 84. Largest Rectangle in Histogram
Difficulty: Hard
Pattern: Monotonic stack
LeetCode: https://leetcode.com/problems/largest-rectangle-in-histogram/

Largest rectangle in a histogram of bar heights.

Hint:
    Stack of indices with non-decreasing heights; on a shorter bar, pop and compute width = i - stack[-1] - 1.
"""
from typing import List


def largest_rectangle_area(heights: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(largest_rectangle_area([2, 1, 5, 6, 2, 3]))  # expected 10
