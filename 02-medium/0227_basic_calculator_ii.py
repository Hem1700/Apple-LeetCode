"""
LC 227. Basic Calculator II
Difficulty: Medium
Pattern: Stack
LeetCode: https://leetcode.com/problems/basic-calculator-ii/

Evaluate a string with + - * / and non-negative ints (no parens). Integer division truncates toward zero.

Hint:
    Walk tokens with a running number and a prev-op; push onto a stack, combining on * / immediately.
"""
def calculate(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(calculate("3+2*2"))   # expected 7
    print(calculate(" 3/2 "))   # expected 1
    print(calculate("3+5 / 2")) # expected 5
