"""
LC 239. Sliding Window Maximum
Difficulty: Hard
Pattern: Monotonic deque
LeetCode: https://leetcode.com/problems/sliding-window-maximum/

Return the max in each window of size k.

Hint:
    Deque of indices, values strictly decreasing. Pop from back while < current; pop from front if out of window.
"""
from typing import List


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3))  # expected [3,3,5,5,6,7]
