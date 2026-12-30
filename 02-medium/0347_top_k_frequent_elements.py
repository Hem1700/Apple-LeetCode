"""
LC 347. Top K Frequent Elements
Difficulty: Medium
Pattern: Heap / bucket sort
LeetCode: https://leetcode.com/problems/top-k-frequent-elements/

Return the k most frequent elements.

Hint:
    Counter then heapq.nlargest(k, counter, key=counter.get). Or bucket sort by frequency for O(n).
"""
from typing import List


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))  # expected [1, 2]
