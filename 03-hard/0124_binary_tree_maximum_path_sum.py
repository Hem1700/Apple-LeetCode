"""
LC 124. Binary Tree Maximum Path Sum
Difficulty: Hard
Pattern: DFS with side-effect
LeetCode: https://leetcode.com/problems/binary-tree-maximum-path-sum/

Any path (sequence of connected nodes, each used once). Max path sum.

Hint:
    At each node compute gain (max contribution going up). Track global best = node + max(0, left) + max(0, right).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def max_path_sum(root: TreeNode) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_path_sum(build_tree([-10, 9, 20, None, None, 15, 7])))  # expected 42
