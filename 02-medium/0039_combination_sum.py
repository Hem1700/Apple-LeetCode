"""
LC 39. Combination Sum
Difficulty: Medium
Pattern: Backtracking
LeetCode: https://leetcode.com/problems/combination-sum/

Return all unique combinations of candidates summing to target. Reuse allowed.

Hint:
    Sort, backtrack with a start index. From each pick, continue from the same index.
"""
from typing import List


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(combination_sum([2, 3, 6, 7], 7))  # expected [[2,2,3],[7]]
