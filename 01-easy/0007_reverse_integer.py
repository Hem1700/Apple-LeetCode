"""
LC 7. Reverse Integer
Difficulty: Easy
Pattern: Math + overflow check
LeetCode: https://leetcode.com/problems/reverse-integer/

Reverse digits of a 32-bit signed integer. Return 0 on overflow.

Hint:
    Repeatedly pop last digit with %10 and //10; check INT_MAX/10 bound before pushing.
"""
def reverse(x: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(reverse(123))      # expected 321
    print(reverse(-123))     # expected -321
    print(reverse(120))      # expected 21
    print(reverse(1534236469))  # expected 0  (overflows)
