"""
LC 27. Remove Element
Difficulty: Easy
Pattern: Read/write two pointers
LeetCode: https://leetcode.com/problems/remove-element/

In-place remove all instances of val. Return new length k.

Hint:
    writer advances only on non-val. nums[writer] = nums[reader].
"""
from typing import List


def remove_element(nums: List[int], val: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    a = [3, 2, 2, 3]
    k = remove_element(a, 3)
    print(k, a[:k])  # expected 2 [2, 2]
