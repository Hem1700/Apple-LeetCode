"""
LC 114. Flatten Binary Tree to Linked List
Difficulty: Medium
Pattern: Reverse preorder DFS
LeetCode: https://leetcode.com/problems/flatten-binary-tree-to-linked-list/

Flatten to a right-only linked list in preorder. In place.

Hint:
    Reverse preorder (right, left, root). Track prev; set node.right=prev, node.left=None.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def flatten(root: TreeNode) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    t = build_tree([1, 2, 5, 3, 4, None, 6])
    flatten(t)
    vals = []
    cur = t
    while cur:
        vals.append(cur.val)
        cur = cur.right
    print(vals)  # expected [1, 2, 3, 4, 5, 6]
