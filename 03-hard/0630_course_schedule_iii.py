"""
LC 630. Course Schedule III
Difficulty: Hard
Pattern: Greedy + max-heap
LeetCode: https://leetcode.com/problems/course-schedule-iii/

Max courses finished by deadline; each course has duration and deadline.

Hint:
    Sort by deadline; keep a max-heap of durations; if cumulative time > deadline, pop the longest.
"""
from typing import List


def schedule_course(courses: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(schedule_course([[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]))  # expected 3
