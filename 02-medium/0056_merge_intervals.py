"""
LC 56. Merge Intervals
Difficulty: Medium
Pattern: Sort by start
LeetCode: https://leetcode.com/problems/merge-intervals/

Merge all overlapping intervals.

Hint:
    Sort by start. Walk; if current.start <= last.end, extend last.end; else append.
"""
from typing import List


def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))  # expected [[1,6],[8,10],[15,18]]
