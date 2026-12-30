"""
LC 442. Find All Duplicates in an Array
Difficulty: Medium
Pattern: Index marking
LeetCode: https://leetcode.com/problems/find-all-duplicates-in-an-array/

All ints that appear twice in [1, n]. O(1) extra space.

Hint:
    Mark index abs(n)-1 negative; if already negative, it's a duplicate.
"""
from typing import List


def find_duplicates(nums: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]))  # expected [2, 3]
