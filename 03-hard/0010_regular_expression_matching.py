"""
LC 10. Regular Expression Matching
Difficulty: Hard
Pattern: DP
LeetCode: https://leetcode.com/problems/regular-expression-matching/

Support '.' and '*'. Match the whole string.

Hint:
    dp[i][j] = True if s[:i] matches p[:j]. '*' means 'match zero of preceding' OR 'match one more'.
"""
def is_match(s: str, p: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_match("aa", "a*"))     # expected True
    print(is_match("ab", ".*"))     # expected True
    print(is_match("mississippi", "mis*is*p*."))  # expected False
