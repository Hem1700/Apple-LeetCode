"""
LC 301. Remove Invalid Parentheses
Difficulty: Hard
Pattern: BFS
LeetCode: https://leetcode.com/problems/remove-invalid-parentheses/

Minimum removals to make s valid; return ALL unique minimum-length valid results.

Hint:
    BFS: start from s, each step generate neighbors by removing one bracket. Stop at first level with any valid.
"""
from typing import List


def remove_invalid_parentheses(s: str) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    print(remove_invalid_parentheses("()())()"))  # expected ["()()()", "(())()"]
