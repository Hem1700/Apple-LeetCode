"""
LC 72. Edit Distance
Difficulty: Hard
Pattern: DP
LeetCode: https://leetcode.com/problems/edit-distance/

Minimum edits (insert/delete/replace) to turn word1 into word2.

Hint:
    dp[i][j] = min(replace, insert, delete) + 1, or dp[i-1][j-1] if chars match.
"""
def min_distance(word1: str, word2: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_distance("horse", "ros"))        # expected 3
    print(min_distance("intention", "execution"))  # expected 5
