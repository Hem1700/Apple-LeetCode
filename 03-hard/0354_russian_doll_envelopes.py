"""
LC 354. Russian Doll Envelopes
Difficulty: Hard
Pattern: 2D sort + LIS
LeetCode: https://leetcode.com/problems/russian-doll-envelopes/

Max Russian-doll nesting of envelopes (strict in both dims).

Hint:
    Sort by w asc, h desc; then LIS on h (strictly increasing).
"""
from typing import List


def max_envelopes(envelopes: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(max_envelopes([[5, 4], [6, 4], [6, 7], [2, 3]]))  # expected 3
