"""
LC 110. Balanced Binary Tree
Difficulty: Easy
Pattern: Post-order DFS
LeetCode: https://leetcode.com/problems/balanced-binary-tree/

Return True if the tree is height-balanced (every node's subtrees differ by at most 1).

Hint:
    Return height from each node; propagate -1 (unbalanced) up the recursion.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def is_balanced(root: TreeNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_balanced(build_tree([3, 9, 20, None, None, 15, 7])))  # expected True
    print(is_balanced(build_tree([1, 2, 2, 3, 3, None, None, 4, 4])))  # expected False
