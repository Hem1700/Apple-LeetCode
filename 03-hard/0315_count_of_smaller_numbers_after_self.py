"""
LC 315. Count of Smaller Numbers After Self
Difficulty: Hard
Pattern: Merge sort / BIT
LeetCode: https://leetcode.com/problems/count-of-smaller-numbers-after-self/

For each i, count nums[j] < nums[i] with j > i.

Hint:
    Merge sort with index tracking; count 'right smaller' moves during merge.
"""
from typing import List


def count_smaller(nums: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(count_smaller([5, 2, 6, 1]))  # expected [2, 1, 1, 0]
