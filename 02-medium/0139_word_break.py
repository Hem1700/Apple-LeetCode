"""
LC 139. Word Break
Difficulty: Medium
Pattern: DP
LeetCode: https://leetcode.com/problems/word-break/

Can s be segmented into space-separated words from the dict?

Hint:
    dp[i] = True if any j < i has dp[j] and s[j:i] in words.
"""
from typing import List


def word_break(s: str, word_dict: List[str]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(word_break("leetcode", ["leet", "code"]))              # expected True
    print(word_break("applepenapple", ["apple", "pen"]))         # expected True
    print(word_break("catsandog", ["cats","dog","sand","and","cat"]))  # expected False
