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
    roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50,'C': 100,  'D': 500,  'M': 1000}
    total = 0
    for i in range(len(s)-1):
        current = roman[s[i]]
        nxt = roman[s[i+1]]
        if current < nxt:
            total -= current
        else:
            total +=current
    total += roman[s[-1]]
    return total


if __name__ == "__main__":
    print(roman_to_int("III"))      # expected 3
    print(roman_to_int("LVIII"))    # expected 58
    print(roman_to_int("MCMXCIV"))  # expected 1994
