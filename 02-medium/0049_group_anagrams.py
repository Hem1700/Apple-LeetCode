"""
LC 49. Group Anagrams
Difficulty: Medium
Pattern: Hashmap with canonical key
LeetCode: https://leetcode.com/problems/group-anagrams/

Group strings that are anagrams of each other.

Hint:
    Key each string by sorted(s) or a 26-count tuple; group in a dict.
"""
from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    # Your code here
    pass


if __name__ == "__main__":
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
