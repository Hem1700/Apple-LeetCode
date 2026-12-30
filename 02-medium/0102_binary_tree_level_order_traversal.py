"""
LC 102. Binary Tree Level Order Traversal
Difficulty: Medium
Pattern: BFS
LeetCode: https://leetcode.com/problems/binary-tree-level-order-traversal/

Return node values level by level, top to bottom.

Hint:
    BFS with a queue; batch nodes by level length.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from typing import List
from _common import TreeNode, build_tree


def level_order(root: TreeNode) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(level_order(build_tree([3, 9, 20, None, None, 15, 7])))  # expected [[3],[9,20],[15,7]]
