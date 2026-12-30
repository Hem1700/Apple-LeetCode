"""
LC 215. Kth Largest Element in an Array
Difficulty: Medium
Pattern: Heap or quickselect
LeetCode: https://leetcode.com/problems/kth-largest-element-in-an-array/

Return the k-th largest element in an unsorted array.

Hint:
    Min-heap of size k, OR quickselect partition. heapq.nlargest(k, nums)[-1] is fine.
"""
from typing import List


def find_kth_largest(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))        # expected 5
    print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # expected 4
