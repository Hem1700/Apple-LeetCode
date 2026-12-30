"""
LC 632. Smallest Range Covering K Lists
Difficulty: Hard
Pattern: Min-heap sliding frontier
LeetCode: https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/

Smallest range [a, b] that contains at least one number from each of k sorted lists.

Hint:
    Min-heap of (val, list_idx, elem_idx); advance the min, track current max; update best range.
"""
from typing import List


def smallest_range(nums: List[List[int]]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(smallest_range([[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]))  # [20, 24]
