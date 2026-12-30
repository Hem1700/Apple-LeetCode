"""
LC 75. Sort Colors
Difficulty: Medium
Pattern: Dutch national flag (3-way)
LeetCode: https://leetcode.com/problems/sort-colors/

Sort an array of 0s, 1s, 2s in place, one pass.

Hint:
    Three pointers: low, mid, high. Swap 0s to low side, 2s to high side; mid walks.
"""
from typing import List


def sort_colors(nums: List[int]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = [2, 0, 2, 1, 1, 0]
    sort_colors(a)
    print(a)  # expected [0, 0, 1, 1, 2, 2]
