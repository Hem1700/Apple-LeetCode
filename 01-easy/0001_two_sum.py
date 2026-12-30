"""
LC 1. Two Sum
Difficulty: Easy
Pattern: Hashmap one-pass
LeetCode: https://leetcode.com/problems/two-sum/

Given an array of integers nums and an integer target, return indices of the two numbers that add up to target. Exactly one solution; no reusing the same index.

Hint:
    Store each value -> index as you scan. For each nums[i], look up (target - nums[i]).
"""
from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    seen = {}
    for i , x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i

if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))  # expected [0, 1]
    print(two_sum([3, 2, 4], 6))       # expected [1, 2]
