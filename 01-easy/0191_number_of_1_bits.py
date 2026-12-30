"""
LC 191. Number of 1 Bits
Difficulty: Easy
Pattern: Bit manipulation
LeetCode: https://leetcode.com/problems/number-of-1-bits/

Count the number of set bits (popcount) in an unsigned 32-bit int.

Hint:
    n &= (n - 1) clears the lowest set bit; loop and count.
"""
def hamming_weight(n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(hamming_weight(11))          # expected 3  (1011)
    print(hamming_weight(2147483645))  # expected 30
