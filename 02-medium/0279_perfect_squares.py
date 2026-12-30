"""
LC 279. Perfect Squares
Difficulty: Medium
Pattern: DP
LeetCode: https://leetcode.com/problems/perfect-squares/

Fewest perfect squares summing to n.

Hint:
    dp[i] = 1 + min(dp[i - k*k]) for k*k <= i.
"""
def num_squares(n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(num_squares(12))  # expected 3 (4+4+4)
    print(num_squares(13))  # expected 2 (4+9)
