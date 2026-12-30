"""
LC 309. Buy/Sell Stock with Cooldown
Difficulty: Medium
Pattern: State DP
LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/

Infinite transactions, 1-day cooldown after a sell.

Hint:
    Three states: hold, sold, rest. Transition each day.
"""
from typing import List


def max_profit_cooldown(prices: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_profit_cooldown([1, 2, 3, 0, 2]))  # expected 3
