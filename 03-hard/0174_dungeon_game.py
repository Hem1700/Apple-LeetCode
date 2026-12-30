"""
LC 174. Dungeon Game
Difficulty: Hard
Pattern: Reverse DP
LeetCode: https://leetcode.com/problems/dungeon-game/

Min initial HP so knight reaches the princess (bottom-right) alive.

Hint:
    DP from the END backwards. dp[i][j] = max(1, min(dp[i+1][j], dp[i][j+1]) - dungeon[i][j]).
"""
from typing import List


def calculate_minimum_hp(dungeon: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(calculate_minimum_hp([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]))  # expected 7
