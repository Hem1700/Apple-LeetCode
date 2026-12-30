"""
LC 129. Sum Root to Leaf Numbers
Difficulty: Medium
Pattern: DFS accumulator
LeetCode: https://leetcode.com/problems/sum-root-to-leaf-numbers/

Sum all root-to-leaf numbers formed by concatenating node values.

Hint:
    DFS with cur = cur*10 + node.val; at leaf add to total.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import TreeNode, build_tree


def sum_numbers(root: TreeNode) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(sum_numbers(build_tree([1, 2, 3])))  # expected 25
