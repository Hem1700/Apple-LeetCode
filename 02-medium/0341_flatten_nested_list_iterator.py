"""
LC 341. Flatten Nested List Iterator
Difficulty: Medium
Pattern: Stack of iterators
LeetCode: https://leetcode.com/problems/flatten-nested-list-iterator/

Iterator over a nested list (each element is int OR another nested list).

Hint:
    Stack of (list, index). On next(), descend into lists lazily.
"""
# LC provides NestedInteger; using a simplified recursive-flatten here.
from typing import List


class NestedIterator:
    def __init__(self, nested):
        pass

    def next(self) -> int:
        pass

    def has_next(self) -> bool:
        pass


if __name__ == "__main__":
    print("Test on LeetCode with their NestedInteger interface.")
