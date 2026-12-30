"""
LC 134. Gas Station
Difficulty: Medium
Pattern: Greedy
LeetCode: https://leetcode.com/problems/gas-station/

Return the starting gas station that allows circling, or -1.

Hint:
    If total gas >= total cost, answer exists. Track running tank; when it goes negative, restart from next station.
"""
from typing import List


def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]))  # expected 3
    print(can_complete_circuit([2, 3, 4], [3, 4, 3]))              # expected -1
