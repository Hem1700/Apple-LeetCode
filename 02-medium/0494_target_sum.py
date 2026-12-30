"""
LC 494. Target Sum
Difficulty: Medium
Pattern: DP (subset sum)
LeetCode: https://leetcode.com/problems/target-sum/

Number of ways to assign +/- to nums so sum == target.

Hint:
    Reduces to subset-sum of (sum+target)/2. Classic knapsack-count DP.
"""
from typing import List


def find_target_sum_ways(nums: List[int], target: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_target_sum_ways([1, 1, 1, 1, 1], 3))  # expected 5
