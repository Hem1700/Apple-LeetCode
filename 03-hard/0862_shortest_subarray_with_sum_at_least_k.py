"""
LC 862. Shortest Subarray with Sum at Least K
Difficulty: Hard
Pattern: Monotonic deque on prefix
LeetCode: https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/

Smallest subarray with sum >= k (nums may be negative).

Hint:
    Prefix sums; monotonic increasing deque; pop front while diff>=k (record length), pop back while prefix<=cur.
"""
from typing import List


def shortest_subarray(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(shortest_subarray([2, -1, 2], 3))  # expected 3
