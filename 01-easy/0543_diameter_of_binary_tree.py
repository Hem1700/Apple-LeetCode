"""
LC 543. Diameter of Binary Tree
Difficulty: Easy
Pattern: DFS with side-effect
LeetCode: https://leetcode.com/problems/diameter-of-binary-tree/

Return the length (in edges) of the longest path between any two nodes.

Hint:
    Recurse height from each node; at each node, best = left_h + right_h (passing through). Track global max.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def diameter_of_binary_tree(root: TreeNode) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(diameter_of_binary_tree(build_tree([1, 2, 3, 4, 5])))  # expected 3
