"""
LC 162. Find Peak Element
Difficulty: Medium
Pattern: Binary search
LeetCode: https://leetcode.com/problems/find-peak-element/

Any peak (nums[i] > both neighbors). Return its index.

Hint:
    Binary search: move toward the larger neighbor.
"""
from typing import List


def find_peak_element(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_peak_element([1, 2, 3, 1]))          # expected 2
    print(find_peak_element([1, 2, 1, 3, 5, 6, 4])) # expected 5
