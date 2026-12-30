"""
LC 493. Reverse Pairs
Difficulty: Hard
Pattern: Merge sort with count
LeetCode: https://leetcode.com/problems/reverse-pairs/

Count i<j with nums[i] > 2*nums[j].

Hint:
    Merge sort; during merge, for each i count j with nums[j]*2 < nums[i].
"""
from typing import List


def reverse_pairs(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(reverse_pairs([1, 3, 2, 3, 1]))  # expected 2
