"""
LC 567. Permutation in String
Difficulty: Medium
Pattern: Sliding window counter
LeetCode: https://leetcode.com/problems/permutation-in-string/

Does s2 contain any permutation of s1 as substring?

Hint:
    Fixed window of len(s1); compare rolling counter to s1's.
"""
def check_inclusion(s1: str, s2: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(check_inclusion("ab", "eidbaooo"))  # expected True
    print(check_inclusion("ab", "eidboaoo"))  # expected False
