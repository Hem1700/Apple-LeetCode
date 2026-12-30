"""
LC 572. Subtree of Another Tree
Difficulty: Easy
Pattern: Recursion / same-tree
LeetCode: https://leetcode.com/problems/subtree-of-another-tree/

Is subRoot a subtree of root?

Hint:
    At each node, check same_tree(node, subRoot); otherwise recurse to children.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def is_subtree(root: TreeNode, sub_root: TreeNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    r = build_tree([3, 4, 5, 1, 2])
    s = build_tree([4, 1, 2])
    print(is_subtree(r, s))  # expected True
