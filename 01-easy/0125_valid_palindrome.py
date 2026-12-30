"""
LC 125. Valid Palindrome
Difficulty: Easy
Pattern: Two pointers + alnum skip
LeetCode: https://leetcode.com/problems/valid-palindrome/

Ignoring non-alphanumerics and case, is the string a palindrome?

Hint:
    Opposite-end pointers; inner-while to skip non-alnum; compare lowercased characters.
"""
def is_palindrome(s: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))  # expected True
    print(is_palindrome("race a car"))                      # expected False
