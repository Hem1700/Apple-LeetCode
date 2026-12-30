"""
LC 207. Course Schedule
Difficulty: Medium
Pattern: Topological sort / cycle detection
LeetCode: https://leetcode.com/problems/course-schedule/

n courses, prerequisites. Can you finish all?

Hint:
    Build graph; detect cycle with DFS coloring, or do Kahn's (BFS on indegrees).
"""
from typing import List


def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(can_finish(2, [[1, 0]]))          # expected True
    print(can_finish(2, [[1, 0], [0, 1]]))  # expected False
