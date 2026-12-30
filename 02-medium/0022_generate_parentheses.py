"""
LC 22. Generate Parentheses
Difficulty: Medium
Pattern: Backtracking
LeetCode: https://leetcode.com/problems/generate-parentheses/

Generate all valid combinations of n pairs of parentheses.

Hint:
    Backtrack with counts of '(' and ')' remaining. Only add ')' when opens placed > closes placed.
"""
from typing import List


def generate_parenthesis(n: int) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    print(generate_parenthesis(3))  # expected ["((()))","(()())","(())()","()(())","()()()"]
