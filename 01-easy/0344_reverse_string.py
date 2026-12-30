"""
LC 344. Reverse String
Difficulty: Easy
Pattern: Two pointers in place
LeetCode: https://leetcode.com/problems/reverse-string/

Reverse a list of characters in place.

Hint:
    Swap s[i] and s[n-1-i] until i >= n-1-i.
"""
from typing import List


def reverse_string(s: List[str]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = ["h", "e", "l", "l", "o"]
    reverse_string(a)
    print(a)  # expected ['o', 'l', 'l', 'e', 'h']
