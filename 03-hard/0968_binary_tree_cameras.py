"""
LC 968. Binary Tree Cameras
Difficulty: Hard
Pattern: Greedy DFS states
LeetCode: https://leetcode.com/problems/binary-tree-cameras/

Minimum cameras to cover every node (each camera covers itself, parent, children).

Hint:
    Post-order; return state (0=needs cover, 1=has camera, 2=covered); parent decides.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def min_camera_cover(root: TreeNode) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_camera_cover(build_tree([0, 0, None, 0, 0])))  # expected 1
