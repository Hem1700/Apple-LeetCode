"""
LC 689. Max Sum 3 Non-Overlapping Subarrays
Difficulty: Hard
Pattern: Prefix + left/right best
LeetCode: https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/

Three non-overlapping subarrays of length k with max total sum; return starting indices.

Hint:
    Prefix window sums; left[i] = best start up to i; right[i] = best start from i; sweep middle.
"""
from typing import List


def max_sum_of_three_subarrays(nums: List[int], k: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_sum_of_three_subarrays([1, 2, 1, 2, 6, 7, 5, 1], 2))  # expected [0, 3, 5]
