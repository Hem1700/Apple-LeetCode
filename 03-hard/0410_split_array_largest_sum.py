"""
LC 410. Split Array Largest Sum
Difficulty: Hard
Pattern: Binary search on the answer
LeetCode: https://leetcode.com/problems/split-array-largest-sum/

Split nums into k non-empty subarrays; minimize the largest subarray sum.

Hint:
    Binary search over possible max sums in [max(nums), sum(nums)]; count partitions needed.
"""
from typing import List


def split_array(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(split_array([7, 2, 5, 10, 8], 2))  # expected 18
