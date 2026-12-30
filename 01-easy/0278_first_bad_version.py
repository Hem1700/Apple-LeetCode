"""
LC 278. First Bad Version
Difficulty: Easy
Pattern: Binary search (leftmost)
LeetCode: https://leetcode.com/problems/first-bad-version/

Minimal n for which isBadVersion(n) returns True.

Hint:
    Standard lower_bound; API costly, so halve the range.
"""
def is_bad_version(v: int) -> bool:
    # Mocked for testing: first bad version is 4.
    return v >= 4


def first_bad_version(n: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(first_bad_version(5))  # expected 4
