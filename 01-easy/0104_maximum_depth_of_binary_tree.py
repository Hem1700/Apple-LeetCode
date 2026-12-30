"""
LC 104. Maximum Depth of Binary Tree
Difficulty: Easy
Pattern: DFS recursion
LeetCode: https://leetcode.com/problems/maximum-depth-of-binary-tree/

Return the height (longest root-to-leaf path) of a binary tree.

Hint:
    max(depth(left), depth(right)) + 1.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def max_depth(root: TreeNode) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_depth(build_tree([3, 9, 20, None, None, 15, 7])))  # expected 3
