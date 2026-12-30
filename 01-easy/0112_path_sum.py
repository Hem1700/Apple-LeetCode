"""
LC 112. Path Sum
Difficulty: Easy
Pattern: DFS
LeetCode: https://leetcode.com/problems/path-sum/

Is there a root-to-leaf path summing to targetSum?

Hint:
    Recurse subtracting; at a leaf return node.val == remaining.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def has_path_sum(root: TreeNode, target: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    t = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    print(has_path_sum(t, 22))  # expected True
