"""
LC 416. Partition Equal Subset Sum
Difficulty: Medium
Pattern: 0/1 knapsack DP
LeetCode: https://leetcode.com/problems/partition-equal-subset-sum/

Can nums be split into two subsets with equal sum?

Hint:
    Target = sum/2 (must be integer). 1D DP over reachable sums.
"""
from typing import List


def can_partition(nums: List[int]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(can_partition([1, 5, 11, 5]))  # expected True
    print(can_partition([1, 2, 3, 5]))   # expected False
