"""
LC 380. Insert Delete GetRandom O(1)
Difficulty: Medium
Pattern: Array + dict swap-trick
LeetCode: https://leetcode.com/problems/insert-delete-getrandom-o1/

Design a set with O(1) insert, remove, getRandom.

Hint:
    Array of values + dict value->index. On remove, swap with last and pop.
"""
import random


class RandomizedSet:
    def __init__(self):
        pass

    def insert(self, val: int) -> bool:
        pass

    def remove(self, val: int) -> bool:
        pass

    def get_random(self) -> int:
        pass


if __name__ == "__main__":
    s = RandomizedSet()
    print(s.insert(1))    # True
    print(s.remove(2))    # False
    print(s.insert(2))    # True
    print(s.get_random()) # 1 or 2
