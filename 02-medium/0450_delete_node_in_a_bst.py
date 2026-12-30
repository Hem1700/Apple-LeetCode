"""
LC 450. Delete Node in a BST
Difficulty: Medium
Pattern: Recursive BST ops
LeetCode: https://leetcode.com/problems/delete-node-in-a-bst/

Delete a node with given key; return modified BST root.

Hint:
    Standard case split: 0/1 children -> replace; 2 children -> inorder successor's value and recurse delete.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def delete_node(root: TreeNode, key: int) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    r = delete_node(build_tree([5, 3, 6, 2, 4, None, 7]), 3)
    print(r.val)  # root still 5
