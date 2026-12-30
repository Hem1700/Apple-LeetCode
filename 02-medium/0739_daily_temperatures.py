"""
LC 739. Daily Temperatures
Difficulty: Medium
Pattern: Monotonic stack
LeetCode: https://leetcode.com/problems/daily-temperatures/

For each day, how many days until a warmer temperature?

Hint:
    Monotonic decreasing stack of indices; pop while current > stack top.
"""
from typing import List


def daily_temperatures(temperatures: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))  # expected [1,1,4,2,1,1,0,0]
