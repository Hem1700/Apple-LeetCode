"""
LC 8. String to Integer (atoi)
Difficulty: Medium
Pattern: Stateful parse
LeetCode: https://leetcode.com/problems/string-to-integer-atoi/

Implement atoi with edge cases (signs, overflow clamp, leading spaces, non-digit stop).

Hint:
    Skip spaces, read optional sign, read digits while clamping to INT_MIN/INT_MAX.
"""
def my_atoi(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(my_atoi("42"))              # expected 42
    print(my_atoi("   -42"))          # expected -42
    print(my_atoi("4193 with words")) # expected 4193
    print(my_atoi("words"))           # expected 0
