"""
LC 224. Basic Calculator
Difficulty: Hard
Pattern: Stack for parens
LeetCode: https://leetcode.com/problems/basic-calculator/

Evaluate string with + - and parentheses (and non-negative ints).

Hint:
    Walk; track sign and result; stack pushes (result, sign) on '(', pops on ')'.
"""
def calculate_basic(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(calculate_basic("1 + 1"))              # expected 2
    print(calculate_basic("(1+(4+5+2)-3)+(6+8)"))# expected 23
