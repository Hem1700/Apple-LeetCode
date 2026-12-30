"""
LC 387. First Unique Character in a String
Difficulty: Easy
Pattern: Counter
LeetCode: https://leetcode.com/problems/first-unique-character-in-a-string/

Return the index of the first non-repeating char, or -1.

Hint:
    Count frequencies; then scan once for the first with count 1.
"""
def first_uniq_char(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(first_uniq_char("leetcode"))     # expected 0
    print(first_uniq_char("loveleetcode")) # expected 2
    print(first_uniq_char("aabb"))         # expected -1
