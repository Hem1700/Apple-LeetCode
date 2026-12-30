"""
LC 151. Reverse Words in a String
Difficulty: Medium
Pattern: Split/strip or in-place
LeetCode: https://leetcode.com/problems/reverse-words-in-a-string/

Reverse the order of words; collapse multiple spaces.

Hint:
    s.strip().split() reverses easily; or two-step in-place (reverse whole, then each word).
"""
def reverse_words(s: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(reverse_words("the sky is blue"))  # expected "blue is sky the"
    print(reverse_words("  hello world  "))  # expected "world hello"
