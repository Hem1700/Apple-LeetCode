"""
LC 118. Pascal's Triangle
Difficulty: Easy
Pattern: Row-by-row DP
LeetCode: https://leetcode.com/problems/pascals-triangle/

Return the first numRows of Pascal's triangle.

Hint:
    row[i][j] = row[i-1][j-1] + row[i-1][j], edges are 1.
"""
from typing import List


def generate(num_rows: int) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(generate(5))  # expected [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
