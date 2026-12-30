"""
LC 621. Task Scheduler
Difficulty: Medium
Pattern: Greedy / math
LeetCode: https://leetcode.com/problems/task-scheduler/

CPU tasks with cooldown n between same letters. Return min intervals.

Hint:
    Count the max-frequency tasks. formula: max(len(tasks), (max_freq - 1) * (n + 1) + how_many_at_max_freq).
"""
from typing import List


def least_interval(tasks: List[str], n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(least_interval(["A","A","A","B","B","B"], 2))  # expected 8
