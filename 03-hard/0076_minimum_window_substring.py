"""
LC 76. Minimum Window Substring
Difficulty: Hard
Pattern: Sliding window
LeetCode: https://leetcode.com/problems/minimum-window-substring/

Smallest substring of s that contains every char of t (with multiplicity).

Hint:
    Variable window with a counter; expand right until all needs met; then shrink left.
"""
def min_window(s: str, t: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(min_window("ADOBECODEBANC", "ABC"))  # expected "BANC"
