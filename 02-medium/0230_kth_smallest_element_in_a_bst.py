"""
LC 230. Kth Smallest Element in a BST
Difficulty: Medium
Pattern: Inorder traversal
LeetCode: https://leetcode.com/problems/kth-smallest-element-in-a-bst/

Return the k-th smallest value in a BST.

Hint:
    Iterative inorder with a stack; count nodes and stop at k.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def kth_smallest(root: TreeNode, k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(kth_smallest(build_tree([3, 1, 4, None, 2]), 1))  # expected 1
