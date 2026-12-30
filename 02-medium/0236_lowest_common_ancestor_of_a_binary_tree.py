"""
LC 236. Lowest Common Ancestor of Binary Tree
Difficulty: Medium
Pattern: DFS recursion
LeetCode: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

Return the LCA of two nodes p and q in a binary tree.

Hint:
    Recurse; if node is p or q, return it. If both sides return non-null, this node is LCA.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    # Your code here
    pass


if __name__ == "__main__":
    t = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    print(lowest_common_ancestor(t, t.left, t.right).val)  # expected 3
