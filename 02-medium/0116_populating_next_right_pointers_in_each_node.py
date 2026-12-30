"""
LC 116. Populating Next Right Pointers
Difficulty: Medium
Pattern: Level pointers
LeetCode: https://leetcode.com/problems/populating-next-right-pointers-in-each-node/

Perfect binary tree: set each node.next to the node to its right (or None).

Hint:
    Walk one level at a time using existing next-pointers; wire children.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Note: LC's problem uses a Node with a .next field; we'll simulate on TreeNode.
from _common import TreeNode


def connect(root):
    # Your code here (assume nodes have a .next attr; add dynamically or adapt)
    pass


if __name__ == "__main__":
    print("Implement on LeetCode's Node class with .next attribute.")
