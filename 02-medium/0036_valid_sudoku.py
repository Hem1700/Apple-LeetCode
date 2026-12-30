"""
LC 36. Valid Sudoku
Difficulty: Medium
Pattern: Hashsets per row/col/box
LeetCode: https://leetcode.com/problems/valid-sudoku/

Is the 9x9 board valid (ignoring whether it's solvable)?

Hint:
    One set per row, column, and 3x3 box. Detect duplicates in one pass.
"""
from typing import List


def is_valid_sudoku(board: List[List[str]]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    b = [["5","3",".",".","7",".",".",".","."],
         ["6",".",".","1","9","5",".",".","."],
         [".","9","8",".",".",".",".","6","."],
         ["8",".",".",".","6",".",".",".","3"],
         ["4",".",".","8",".","3",".",".","1"],
         ["7",".",".",".","2",".",".",".","6"],
         [".","6",".",".",".",".","2","8","."],
         [".",".",".","4","1","9",".",".","5"],
         [".",".",".",".","8",".",".","7","9"]]
    print(is_valid_sudoku(b))  # expected True
