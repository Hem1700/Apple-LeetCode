"""
LC 50. Pow(x, n)
Difficulty: Medium
Pattern: Fast exponentiation
LeetCode: https://leetcode.com/problems/powx-n/

Implement pow(x, n) in O(log n).

Hint:
    Recursive halving: pow(x, n) = pow(x*x, n//2) * (x if n odd). Handle negative n.
"""
def my_pow(x: float, n: int) -> float:
    # Your code here
    pass


if __name__ == "__main__":
    print(my_pow(2.0, 10))   # expected 1024.0
    print(my_pow(2.0, -2))   # expected 0.25
