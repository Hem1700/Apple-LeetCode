"""
LC 98. Validate Binary Search Tree
Difficulty: Medium
Pattern: DFS with bounds
LeetCode: https://leetcode.com/problems/validate-binary-search-tree/

Is the tree a valid BST?

Hint:
    Recurse with (lo, hi) bounds; each node must satisfy lo < node.val < hi.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def is_valid_bst(root: TreeNode) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_valid_bst(build_tree([2, 1, 3])))         # expected True
    print(is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6])))  # expected False
