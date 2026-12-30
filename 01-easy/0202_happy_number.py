"""
LC 202. Happy Number
Difficulty: Easy
Pattern: Cycle detection on int sequence
LeetCode: https://leetcode.com/problems/happy-number/

Replace n with the sum of squared digits repeatedly. Return True if it reaches 1.

Hint:
    Floyd cycle detection OR a seen-set. If we ever revisit, it's a cycle and not happy.
"""
def is_happy(n: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_happy(19))  # expected True
    print(is_happy(2))   # expected False
