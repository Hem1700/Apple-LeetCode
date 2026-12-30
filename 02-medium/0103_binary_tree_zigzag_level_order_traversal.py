"""
LC 103. Binary Tree Zigzag Level Order Traversal
Difficulty: Medium
Pattern: BFS with flip
LeetCode: https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/

Return level-order with alternating left-to-right / right-to-left per level.

Hint:
    BFS; if level index is odd, reverse the accumulated list for that level.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from typing import List
from _common import TreeNode, build_tree


def zigzag_level_order(root: TreeNode) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(zigzag_level_order(build_tree([3, 9, 20, None, None, 15, 7])))  # [[3],[20,9],[15,7]]
