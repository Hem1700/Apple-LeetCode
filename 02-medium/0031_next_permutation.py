"""
LC 31. Next Permutation
Difficulty: Medium
Pattern: In-place lexicographic step
LeetCode: https://leetcode.com/problems/next-permutation/

Rearrange nums into the next lexicographic permutation. If none, sort ascending.

Hint:
    Find longest non-increasing suffix; swap pivot with the just-larger in the suffix; reverse the suffix.
"""
from typing import List


def next_permutation(nums: List[int]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = [1, 2, 3]
    next_permutation(a); print(a)  # expected [1, 3, 2]
    a = [3, 2, 1]
    next_permutation(a); print(a)  # expected [1, 2, 3]
