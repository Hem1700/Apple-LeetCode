"""
LC 297. Serialize and Deserialize Binary Tree
Difficulty: Hard
Pattern: Preorder with nulls
LeetCode: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

Design serialize() / deserialize() for a binary tree.

Hint:
    Preorder traversal with '#' for None; deserialize with an iterator consuming tokens.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


class Codec:
    def serialize(self, root: TreeNode) -> str:
        pass

    def deserialize(self, data: str) -> TreeNode:
        pass


if __name__ == "__main__":
    c = Codec()
    t = build_tree([1, 2, 3, None, None, 4, 5])
    s = c.serialize(t)
    print(s)
    print(c.deserialize(s).val)  # expected 1
