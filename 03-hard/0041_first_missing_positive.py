"""
LC 41. First Missing Positive
Difficulty: Hard
Pattern: Cyclic sort / index as hash
LeetCode: https://leetcode.com/problems/first-missing-positive/

Find the smallest missing positive integer. O(n) time, O(1) extra space.

Hint:
    Place each number at index value-1 by swapping; then scan for the first i where nums[i] != i+1.
"""
from typing import List


def first_missing_positive(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(first_missing_positive([1, 2, 0]))      # expected 3
    print(first_missing_positive([3, 4, -1, 1]))  # expected 2
