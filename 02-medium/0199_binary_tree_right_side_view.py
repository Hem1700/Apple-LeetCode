"""
LC 199. Binary Tree Right Side View
Difficulty: Medium
Pattern: BFS last per level
LeetCode: https://leetcode.com/problems/binary-tree-right-side-view/

Return nodes visible from the right side of the tree, top to bottom.

Hint:
    BFS level order; last node of each level goes in the answer.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from typing import List
from _common import TreeNode, build_tree


def right_side_view(root: TreeNode) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(right_side_view(build_tree([1, 2, 3, None, 5, None, 4])))  # expected [1,3,4]
