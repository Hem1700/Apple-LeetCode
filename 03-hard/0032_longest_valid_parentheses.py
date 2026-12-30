"""
LC 32. Longest Valid Parentheses
Difficulty: Hard
Pattern: Stack of indices / DP
LeetCode: https://leetcode.com/problems/longest-valid-parentheses/

Length of the longest valid parentheses substring.

Hint:
    Stack of indices; push -1 as base. On '(': push index. On ')': pop; if empty push index; else length = i - stack[-1].
"""
def longest_valid_parentheses(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_valid_parentheses("(()"))         # expected 2
    print(longest_valid_parentheses(")()())"))      # expected 4
