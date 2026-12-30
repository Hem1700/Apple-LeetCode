"""
LC 20. Valid Parentheses
Difficulty: Easy
Pattern: Stack
LeetCode: https://leetcode.com/problems/valid-parentheses/

Given a string of '()[]{}' characters, determine if the brackets are balanced and properly nested.

Hint:
    Push openers onto a stack; on a closer, check that the stack top is its matching opener.
"""
def is_valid(s: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_valid("()[]{}"))  # expected True
    print(is_valid("(]"))      # expected False
    print(is_valid("([)]"))    # expected False
