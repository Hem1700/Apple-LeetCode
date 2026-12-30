"""
LC 242. Valid Anagram
Difficulty: Easy
Pattern: Counter
LeetCode: https://leetcode.com/problems/valid-anagram/

Return True if t is an anagram of s.

Hint:
    Compare Counter(s) == Counter(t). Or sort both.
"""
def is_anagram(s: str, t: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))  # expected True
    print(is_anagram("rat", "car"))          # expected False
