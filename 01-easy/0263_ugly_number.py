"""
LC 263. Ugly Number
Difficulty: Easy
Pattern: Factor out 2/3/5
LeetCode: https://leetcode.com/problems/ugly-number/

An ugly number has only 2, 3, 5 as prime factors. Is n ugly?

Hint:
    Divide out 2, 3, 5 while possible. End at 1 -> ugly.
"""
def is_ugly(n: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_ugly(6))   # expected True
    print(is_ugly(1))   # expected True
    print(is_ugly(14))  # expected False
