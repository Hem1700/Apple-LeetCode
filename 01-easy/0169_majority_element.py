"""
LC 169. Majority Element
Difficulty: Easy
Pattern: Boyer-Moore voting
LeetCode: https://leetcode.com/problems/majority-element/

The majority element appears more than n/2 times. Return it.

Hint:
    Boyer-Moore: keep a candidate and a count; count++ on match, count-- otherwise, reset when count hits 0.
"""
from typing import List


def majority_element(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(majority_element([3, 2, 3]))                 # expected 3
    print(majority_element([2, 2, 1, 1, 1, 2, 2]))     # expected 2
