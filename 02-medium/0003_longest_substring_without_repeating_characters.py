"""
LC 3. Longest Substring Without Repeating Characters
Difficulty: Medium
Pattern: Sliding window + hashmap
LeetCode: https://leetcode.com/problems/longest-substring-without-repeating-characters/

Return the length of the longest substring without repeating characters.

Hint:
    Variable window; move right, shrink left when a dup appears. Track last-seen index per char.
"""
def length_of_longest_substring(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(length_of_longest_substring("abcabcbb"))  # expected 3
    print(length_of_longest_substring("pwwkew"))    # expected 3
