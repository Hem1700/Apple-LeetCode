"""
LC 283. Move Zeroes
Difficulty: Easy
Pattern: Read/write two pointers
LeetCode: https://leetcode.com/problems/move-zeroes/

Move all zeroes to the end, preserving the relative order of non-zeros. In place.

Hint:
    writer only advances on non-zero; swap(nums[writer], nums[reader]).
"""
from typing import List


def move_zeroes(nums: List[int]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = [0, 1, 0, 3, 12]
    move_zeroes(a)
    print(a)  # expected [1, 3, 12, 0, 0]
