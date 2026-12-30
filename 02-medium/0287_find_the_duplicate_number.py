"""
LC 287. Find the Duplicate Number
Difficulty: Medium
Pattern: Floyd's on index chain
LeetCode: https://leetcode.com/problems/find-the-duplicate-number/

n+1 ints in [1,n]; exactly one duplicate. Find it, O(1) space.

Hint:
    Treat nums as linked-list nexts (i -> nums[i]); Floyd cycle-start finds the duplicate.
"""
from typing import List


def find_duplicate(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_duplicate([1, 3, 4, 2, 2]))  # expected 2
