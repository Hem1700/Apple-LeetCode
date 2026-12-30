"""
LC 210. Course Schedule II
Difficulty: Medium
Pattern: Topological sort
LeetCode: https://leetcode.com/problems/course-schedule-ii/

Return a valid order to finish courses, or [].

Hint:
    Kahn's BFS: build indegree, enqueue 0s, pop and append, decrement neighbors.
"""
from typing import List


def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))  # one valid order
