"""
LC 424. Longest Repeating Character Replacement
Difficulty: Medium
Pattern: Sliding window
LeetCode: https://leetcode.com/problems/longest-repeating-character-replacement/

Longest substring where you can replace at most k chars to make all same.

Hint:
    Window; track max-freq. Shrink while (window_len - max_freq) > k.
"""
def character_replacement(s: str, k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    print(character_replacement("ABAB", 2))    # expected 4
    print(character_replacement("AABABBA", 1)) # expected 4
