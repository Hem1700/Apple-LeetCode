"""
LC 15. 3Sum
Difficulty: Medium
Pattern: Sort + two pointers
LeetCode: https://leetcode.com/problems/3sum/

All unique triplets [a, b, c] with a+b+c == 0.

Hint:
    Sort. Fix i; two-pointer on the rest. Dedupe i, and dedupe left/right after finding a match.
"""
from typing import List


def three_sum(nums: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(three_sum([-1, 0, 1, 2, -1, -4]))  # expected [[-1,-1,2],[-1,0,1]]
