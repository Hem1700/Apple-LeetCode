"""
LC 735. Asteroid Collision
Difficulty: Medium
Pattern: Stack
LeetCode: https://leetcode.com/problems/asteroid-collision/

Simulate asteroid collisions. Positive = right, negative = left.

Hint:
    Stack; on a negative asteroid, pop positives smaller in magnitude; cancel on equal; skip on larger.
"""
from typing import List


def asteroid_collision(asteroids: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    print(asteroid_collision([5, 10, -5]))     # expected [5, 10]
    print(asteroid_collision([10, 2, -5]))     # expected [10]
