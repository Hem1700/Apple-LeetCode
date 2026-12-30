"""
LC 205. Isomorphic Strings
Difficulty: Easy
Pattern: Two hashmaps
LeetCode: https://leetcode.com/problems/isomorphic-strings/

Are s and t isomorphic? Each char in s maps to one in t, and vice versa.

Hint:
    Two dicts to enforce bijection: s->t and t->s. Reject on conflict.
"""
def is_isomorphic(s: str, t: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_isomorphic("egg", "add"))     # expected True
    print(is_isomorphic("foo", "bar"))     # expected False
    print(is_isomorphic("paper", "title")) # expected True
