"""
LC 226. Invert Binary Tree
Difficulty: Easy
Pattern: Recursion
LeetCode: https://leetcode.com/problems/invert-binary-tree/

Invert a binary tree (swap left and right at every node).

Hint:
    Recurse, swap children. One liner.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def invert_tree(root: TreeNode) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    t = invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))
    print(t.val, t.left.val, t.right.val)  # expected 4 7 2
