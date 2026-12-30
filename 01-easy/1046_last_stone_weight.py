"""
LC 1046. Last Stone Weight
Difficulty: Easy
Pattern: Max-heap simulation
LeetCode: https://leetcode.com/problems/last-stone-weight/

Smash two heaviest stones each round; return remaining weight (or 0).

Hint:
    Python heapq is min-heap; push negatives.
"""
from typing import List


def last_stone_weight(stones: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(last_stone_weight([2, 7, 4, 1, 8, 1]))  # expected 1
