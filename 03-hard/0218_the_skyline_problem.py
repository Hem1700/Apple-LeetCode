"""
LC 218. The Skyline Problem
Difficulty: Hard
Pattern: Sweep line + heap
LeetCode: https://leetcode.com/problems/the-skyline-problem/

Return the skyline keypoints (x, h) from building rectangles.

Hint:
    Events at building edges; max-heap of active heights; emit keypoint when top of heap changes.
"""
from typing import List


def get_skyline(buildings: List[List[int]]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(get_skyline([[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]))
