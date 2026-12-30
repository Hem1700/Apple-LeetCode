"""
LC 17. Letter Combinations of a Phone Number
Difficulty: Medium
Pattern: Backtracking
LeetCode: https://leetcode.com/problems/letter-combinations-of-a-phone-number/

Given digits 2-9, return all possible letter combos from the phone mapping.

Hint:
    Map digit -> letters. Recurse by digit; at each, branch on each letter.
"""
from typing import List


def letter_combinations(digits: str) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    print(letter_combinations("23"))  # expected ["ad","ae","af","bd","be","bf","cd","ce","cf"]
