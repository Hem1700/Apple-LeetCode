"""
LC 322. Coin Change
Difficulty: Medium
Pattern: Unbounded knapsack DP
LeetCode: https://leetcode.com/problems/coin-change/

Fewest coins to make amount. -1 if impossible.

Hint:
    dp[a] = min(dp[a-c] + 1 for c in coins). Base dp[0]=0.
"""
from typing import List


def coin_change(coins: List[int], amount: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(coin_change([1, 2, 5], 11))  # expected 3
    print(coin_change([2], 3))         # expected -1
