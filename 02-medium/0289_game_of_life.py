"""
LC 289. Game of Life
Difficulty: Medium
Pattern: In-place encoding
LeetCode: https://leetcode.com/problems/game-of-life/

Apply Conway's rules in place.

Hint:
    Encode state transitions as 2 bits: low bit = old, high bit = new. Right-shift at end.
"""
from typing import List


def game_of_life(board: List[List[int]]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    b = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
    game_of_life(b); print(b)
