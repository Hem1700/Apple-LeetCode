"""
LC 1143. Longest Common Subsequence
Difficulty: Medium
Pattern: DP
LeetCode: https://leetcode.com/problems/longest-common-subsequence/

Length of the LCS of text1 and text2.

Hint:
    dp[i][j] = dp[i-1][j-1]+1 if chars match else max(dp[i-1][j], dp[i][j-1]).
"""
def longest_common_subsequence(text1: str, text2: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(longest_common_subsequence("abcde", "ace"))  # expected 3
