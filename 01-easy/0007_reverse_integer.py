"""
LC 7. Reverse Integer
Difficulty: Easy
Pattern: Math + overflow check
LeetCode: https://leetcode.com/problems/reverse-integer/

Reverse digits of a 32-bit signed integer. Return 0 on overflow.

Hint:
    Repeatedly pop last digit with %10 and //10; check INT_MAX/10 bound before pushing.
"""
def reverse(n: int) -> int:
    INT_MIN, INT_MAX = -2**31, 2**31 - 1  # -2147483648 to 2147483647
    sign = -1 if n < 0 else 1
    n = abs(n)
    rev = 0

    while n > 0:
        digit = n % 10
        # Strict 32-bit check before multiplying by 10
        if rev > (INT_MAX - digit) // 10:
            return 0
        rev = rev * 10 + digit
        n //= 10

    res = sign * rev
    return res if INT_MIN <= res <= INT_MAX else 0

if __name__ == "__main__":
    print(reverse(123))      # expected 321
    print(reverse(-123))     # expected -321
    print(reverse(120))      # expected 21
    print(reverse(1534236469))  # expected 0  (overflows)
