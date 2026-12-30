"""
LC 617. Merge Two Binary Trees
Difficulty: Easy
Pattern: Recursion
LeetCode: https://leetcode.com/problems/merge-two-binary-trees/

Merge two trees by summing overlapping nodes.

Hint:
    If either is None return the other; else make a new node with sum, recurse on children.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def merge_trees(t1: TreeNode, t2: TreeNode) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    t = merge_trees(build_tree([1, 3, 2, 5]), build_tree([2, 1, 3, None, 4, None, 7]))
    print(t.val)  # expected 3
