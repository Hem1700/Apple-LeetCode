"""
LC 108. Convert Sorted Array to BST
Difficulty: Easy
Pattern: Divide and conquer
LeetCode: https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/

Convert a sorted array into a height-balanced BST.

Hint:
    Pick the middle as root; recurse on left and right halves.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from typing import List
from _common import TreeNode


def sorted_array_to_bst(nums: List[int]) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    t = sorted_array_to_bst([-10, -3, 0, 5, 9])
    print(t.val if t else None)  # expected 0 (or another valid middle)
