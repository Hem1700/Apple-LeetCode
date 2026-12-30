"""
LC 91. Decode Ways
Difficulty: Medium
Pattern: DP
LeetCode: https://leetcode.com/problems/decode-ways/

'A'=1, 'B'=2, ..., 'Z'=26. How many ways to decode a digit string?

Hint:
    dp[i] = dp[i-1] (if digit valid) + dp[i-2] (if two-digit in [10,26]).
"""
def num_decodings(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(num_decodings("12"))    # expected 2
    print(num_decodings("226"))   # expected 3
    print(num_decodings("06"))    # expected 0
