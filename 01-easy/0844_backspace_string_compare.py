"""
LC 844. Backspace String Compare
Difficulty: Easy
Pattern: Stack or two-pointer from back
LeetCode: https://leetcode.com/problems/backspace-string-compare/

Treat '#' as backspace. Are s and t equal after processing?

Hint:
    Build cleaned strings with a stack, OR two-pointer from the end tracking skip counts.
"""
def backspace_compare(s: str, t: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    print(backspace_compare("ab#c", "ad#c"))    # expected True
    print(backspace_compare("a##c", "#a#c"))    # expected True
    print(backspace_compare("a#c", "b"))        # expected False
