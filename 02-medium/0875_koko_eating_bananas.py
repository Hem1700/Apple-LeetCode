"""
LC 875. Koko Eating Bananas
Difficulty: Medium
Pattern: Binary search on the answer
LeetCode: https://leetcode.com/problems/koko-eating-bananas/

Minimum eating speed k so Koko finishes all piles in h hours.

Hint:
    Binary search over k in [1, max(piles)]; count hours with ceil(pile/k).
"""
from typing import List


def min_eating_speed(piles: List[int], h: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_eating_speed([3, 6, 7, 11], 8))             # expected 4
    print(min_eating_speed([30, 11, 23, 4, 20], 5))       # expected 30
