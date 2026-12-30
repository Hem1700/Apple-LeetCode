"""
LC 189. Rotate Array
Difficulty: Medium
Pattern: Three reversals
LeetCode: https://leetcode.com/problems/rotate-array/

Rotate array right by k. In place, O(1) space.

Hint:
    Reverse whole; reverse first k; reverse last n-k.
"""
from typing import List


def rotate_array(nums: List[int], k: int) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = [1, 2, 3, 4, 5, 6, 7]
    rotate_array(a, 3); print(a)  # expected [5,6,7,1,2,3,4]
