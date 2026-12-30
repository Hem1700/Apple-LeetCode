"""
LC 253. Meeting Rooms II
Difficulty: Medium
Pattern: Heap / sweep line
LeetCode: https://leetcode.com/problems/meeting-rooms-ii/

Minimum number of meeting rooms required.

Hint:
    Sort by start; min-heap of end times. If earliest end <= current start, reuse.
"""
from typing import List


def min_meeting_rooms(intervals: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_meeting_rooms([[0, 30], [5, 10], [15, 20]]))  # expected 2
