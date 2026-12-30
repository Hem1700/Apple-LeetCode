"""
LC 90. Subsets II
Difficulty: Medium
Pattern: Backtracking + dedupe
LeetCode: https://leetcode.com/problems/subsets-ii/

Return all unique subsets when nums may contain duplicates.

Hint:
    Sort; skip index i if i > start and nums[i] == nums[i-1].
"""
from typing import List


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(subsets_with_dup([1, 2, 2]))
