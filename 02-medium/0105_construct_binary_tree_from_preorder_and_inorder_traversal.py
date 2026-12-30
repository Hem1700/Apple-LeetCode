"""
LC 105. Construct Binary Tree from Preorder/Inorder
Difficulty: Medium
Pattern: Recursion + hashmap
LeetCode: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

Build a tree from preorder and inorder arrays.

Hint:
    Preorder[0] is root; find it in inorder to split left and right subtrees. Dict for O(1) lookups.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from typing import List
from _common import TreeNode


def build_tree_pi(preorder: List[int], inorder: List[int]) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    t = build_tree_pi([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    print(t.val)  # expected 3
