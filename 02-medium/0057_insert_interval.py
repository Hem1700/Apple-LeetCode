"""
LC 57. Insert Interval
Difficulty: Medium
Pattern: Sweep
LeetCode: https://leetcode.com/problems/insert-interval/

Insert newInterval into a sorted non-overlapping list and merge if needed.

Hint:
    Collect non-overlapping prefix; merge the overlapping chunk into newInterval; append the rest.
"""
from typing import List


def insert(intervals: List[List[int]], new_interval: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(insert([[1, 3], [6, 9]], [2, 5]))  # expected [[1,5],[6,9]]
