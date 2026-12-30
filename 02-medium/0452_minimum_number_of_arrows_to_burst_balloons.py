"""
LC 452. Min Arrows to Burst Balloons
Difficulty: Medium
Pattern: Greedy on end
LeetCode: https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

Each arrow burst all balloons whose intervals contain its x. Minimum arrows?

Hint:
    Sort by end; greedily shoot at end of first, skip all containing it, repeat.
"""
from typing import List


def find_min_arrow_shots(points: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_min_arrow_shots([[10, 16], [2, 8], [1, 6], [7, 12]]))  # expected 2
