"""
LC 47. Permutations II
Difficulty: Medium
Pattern: Backtracking + dedupe
LeetCode: https://leetcode.com/problems/permutations-ii/

Return unique permutations of a list that may contain duplicates.

Hint:
    Sort; skip picking a value equal to the previous if that previous was not used.
"""
from typing import List


def permute_unique(nums: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(permute_unique([1, 1, 2]))  # expected [[1,1,2],[1,2,1],[2,1,1]]
