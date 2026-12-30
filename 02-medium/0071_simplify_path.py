"""
LC 71. Simplify Path
Difficulty: Medium
Pattern: Stack
LeetCode: https://leetcode.com/problems/simplify-path/

Simplify a Unix-style absolute path.

Hint:
    Split by '/'. For each part: '' or '.' ignore; '..' pop; else push. Join with '/'.
"""
def simplify_path(path: str) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    print(simplify_path("/home/"))        # expected "/home"
    print(simplify_path("/a/./b/../../c/"))  # expected "/c"
