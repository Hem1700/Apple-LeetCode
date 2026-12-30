"""
LC 70. Climbing Stairs
Difficulty: Easy
Pattern: DP / Fibonacci
LeetCode: https://leetcode.com/problems/climbing-stairs/

You can climb 1 or 2 steps at a time. How many distinct ways to reach step n?

Hint:
    f(n) = f(n-1) + f(n-2). Rolling pair of ints is enough.
"""
def climb_stairs(n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(climb_stairs(2))  # expected 2
    print(climb_stairs(3))  # expected 3
    print(climb_stairs(5))  # expected 8
