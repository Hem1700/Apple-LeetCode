"""
LC 13. Roman to Integer
Difficulty: Easy
Pattern: Lookup + peek-ahead
LeetCode: https://leetcode.com/problems/roman-to-integer/

Convert a Roman numeral to an integer.

Hint:
    Walk left to right; if cur < next, subtract; else add.
"""
def roman_to_int(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(roman_to_int("III"))      # expected 3
    print(roman_to_int("LVIII"))    # expected 58
    print(roman_to_int("MCMXCIV"))  # expected 1994
