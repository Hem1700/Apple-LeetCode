"""
LC 55. Jump Game
Difficulty: Medium
Pattern: Greedy
LeetCode: https://leetcode.com/problems/jump-game/

From index 0, nums[i] is max jump length. Can you reach the last index?

Hint:
    Track the furthest reachable index as you scan; return False if i > reach.
"""
from typing import List


def can_jump(nums: List[int]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(can_jump([2, 3, 1, 1, 4]))  # expected True
    print(can_jump([3, 2, 1, 0, 4]))  # expected False
