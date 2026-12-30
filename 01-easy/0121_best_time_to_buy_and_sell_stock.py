"""
LC 121. Best Time to Buy and Sell Stock
Difficulty: Easy
Pattern: One-pass min tracking
LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Given daily prices, find the maximum profit from a single buy+sell. Must sell after buying.

Hint:
    Track the minimum price seen so far; profit = price - min_so_far.
"""
from typing import List


def max_profit(prices: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # expected 5
    print(max_profit([7, 6, 4, 3, 1]))     # expected 0
