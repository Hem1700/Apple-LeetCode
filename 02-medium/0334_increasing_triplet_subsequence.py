"""
LC 334. Increasing Triplet Subsequence
Difficulty: Medium
Pattern: Two rolling bounds
LeetCode: https://leetcode.com/problems/increasing-triplet-subsequence/

Is there i < j < k with nums[i] < nums[j] < nums[k]?

Hint:
    Track first and second smallest. Any value > second means triplet exists.
"""
from typing import List


def increasing_triplet(nums: List[int]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(increasing_triplet([1, 2, 3, 4, 5]))  # expected True
    print(increasing_triplet([5, 4, 3, 2, 1]))  # expected False
