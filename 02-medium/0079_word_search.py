"""
LC 79. Word Search
Difficulty: Medium
Pattern: DFS + backtracking on grid
LeetCode: https://leetcode.com/problems/word-search/

Does word exist in the board as a path of adjacent cells (no reuse)?

Hint:
    DFS from each start cell; mark visited; unmark on backtrack.
"""
from typing import List


def exist(board: List[List[str]], word: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    b = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    print(exist(b, "ABCCED"))  # expected True
    print(exist(b, "ABCB"))    # expected False
