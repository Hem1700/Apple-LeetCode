"""
LC 100. Same Tree
Difficulty: Easy
Pattern: Recursion
LeetCode: https://leetcode.com/problems/same-tree/

Return True if two binary trees are structurally identical with equal values.

Hint:
    Both None -> True; one None -> False; else values equal AND both subtrees same.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def is_same_tree(p: TreeNode, q: TreeNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_same_tree(build_tree([1, 2, 3]), build_tree([1, 2, 3])))  # expected True
    print(is_same_tree(build_tree([1, 2]), build_tree([1, None, 2])))  # expected False
