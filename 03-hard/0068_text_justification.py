"""
LC 68. Text Justification
Difficulty: Hard
Pattern: Greedy packing
LeetCode: https://leetcode.com/problems/text-justification/

Full-justify words into lines of exactly maxWidth.

Hint:
    Pack words greedily; distribute extra spaces evenly (last line is left-justified).
"""
from typing import List


def full_justify(words: List[str], max_width: int) -> List[str]:
    # Your code here
    pass


if __name__ == "__main__":
    for line in full_justify(["This", "is", "an", "example", "of", "text", "justification."], 16):
        print(repr(line))
