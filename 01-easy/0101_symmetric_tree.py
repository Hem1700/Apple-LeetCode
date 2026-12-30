"""
LC 101. Symmetric Tree
Difficulty: Easy
Pattern: Mirror recursion
LeetCode: https://leetcode.com/problems/symmetric-tree/

Determine if a binary tree is a mirror of itself (left and right subtrees reflect).

Hint:
    Recurse with (left, right); check left.val == right.val and (left.left mirrors right.right) and (left.right mirrors right.left).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def is_symmetric(root: TreeNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_symmetric(build_tree([1, 2, 2, 3, 4, 4, 3])))  # expected True
    print(is_symmetric(build_tree([1, 2, 2, None, 3, None, 3])))  # expected False
