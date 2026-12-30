"""
LC 1249. Min Remove to Make Valid Parentheses
Difficulty: Medium
Pattern: Stack or two-pass
LeetCode: https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/

Delete minimum chars so parentheses are valid.

Hint:
    Stack of '(' indices; also drop unmatched ')'. Build result from kept indices.
"""
def min_remove_to_make_valid(s: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_remove_to_make_valid("lee(t(c)o)de)"))  # one valid: "lee(t(c)o)de"
    print(min_remove_to_make_valid("))(("))           # expected ""
