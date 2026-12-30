"""
LC 94. Binary Tree Inorder Traversal
Difficulty: Easy
Pattern: Recursion / stack
LeetCode: https://leetcode.com/problems/binary-tree-inorder-traversal/

Return the inorder (left, root, right) traversal of a binary tree.

Hint:
    Recursive is trivial; iterative uses a stack and walks left as far as possible before popping.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from typing import List
from _common import TreeNode, build_tree


def inorder_traversal(root: TreeNode) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(inorder_traversal(build_tree([1, None, 2, 3])))  # expected [1, 3, 2]
