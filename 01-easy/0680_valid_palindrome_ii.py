"""
LC 680. Valid Palindrome II
Difficulty: Easy
Pattern: Two pointers with one skip
LeetCode: https://leetcode.com/problems/valid-palindrome-ii/

Palindrome after deleting at most one char?

Hint:
    Two pointers; on mismatch try skipping left OR right once, each a plain palindrome check.
"""
def valid_palindrome(s: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(valid_palindrome("aba"))   # expected True
    print(valid_palindrome("abca"))  # expected True
    print(valid_palindrome("abc"))   # expected False
