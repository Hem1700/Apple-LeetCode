"""
LC 150. Evaluate Reverse Polish Notation
Difficulty: Medium
Pattern: Stack
LeetCode: https://leetcode.com/problems/evaluate-reverse-polish-notation/

Evaluate an RPN expression.

Hint:
    Stack of ints; on operator pop two, apply, push.
"""
from typing import List


def eval_rpn(tokens: List[str]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(eval_rpn(["2", "1", "+", "3", "*"]))     # expected 9
    print(eval_rpn(["4", "13", "5", "/", "+"]))    # expected 6
